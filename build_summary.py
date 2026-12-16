#!/usr/bin/env python3
"""Build course_summary.pdf from summary/front.html and summary/group_*.html.

Usage: python3 build_summary.py
"""
import glob
import os
import re
import subprocess
import sys
import tempfile
from html.parser import HTMLParser

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "summary")
OUT = os.path.join(HERE, "course_summary.pdf")
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

ALLOWED = {"section", "h2", "h3", "p", "ul", "ol", "li", "dl", "dt", "dd", "pre", "code",
           "table", "tr", "th", "td", "strong", "em", "span", "thead", "tbody", "br", "b", "i"}
ORDER = (["L%d" % i for i in range(1, 5)] + ["A1"] + ["L%d" % i for i in range(5, 9)] + ["A2"]
         + ["L%d" % i for i in range(9, 13)] + ["A3"] + ["L%d" % i for i in range(13, 17)] + ["A4"]
         + ["L%d" % i for i in range(17, 21)] + ["A5"] + ["L%d" % i for i in range(21, 25)] + ["A6"])

CSS = """
@page { size: Letter; margin: 16mm 15mm 17mm 15mm;
  @bottom-center { content: counter(page); font: 8.5pt Helvetica, Arial, sans-serif; color: #666; } }
* { box-sizing: border-box; }
body { font: 9.6pt/1.38 Helvetica, Arial, sans-serif; color: #111; margin: 0; }
h1 { font-size: 23pt; margin: 0 0 3pt; letter-spacing: -0.2pt; }
.sub { color: #444; font-size: 11pt; margin: 0 0 12pt; }
.part { break-before: page; font-size: 17pt; margin: 0 0 8pt; padding-bottom: 4pt; border-bottom: 2pt solid #111; }
section { margin: 0 0 14pt; }
section.lec, section.asg { border-top: 1.5pt solid #111; padding-top: 5pt; }
section.asg { border-top: 1pt dashed #777; }
h2 { font-size: 13pt; margin: 0 0 4pt; break-after: avoid; }
.tag { display: inline-block; background: #111; color: #fff; font-size: 9pt; padding: 1pt 5pt 0; border-radius: 2pt;
  margin-right: 5pt; vertical-align: 1.5pt; }
section.asg .tag { background: #555; }
h3 { font-size: 8.4pt; text-transform: uppercase; letter-spacing: 0.7pt; color: #0b4f8a; margin: 7pt 0 2pt; break-after: avoid; }
p { margin: 0 0 4pt; }
p.gist { font-size: 10pt; color: #222; background: #f1f4f8; border-left: 3pt solid #0b4f8a; padding: 3pt 6pt; margin-bottom: 5pt; }
ul, ol { margin: 0 0 4pt; padding-left: 14pt; }
li { margin: 0 0 1.6pt; break-inside: avoid; }
ul.traps li { list-style: none; position: relative; }
ul.traps li::before { content: "!"; position: absolute; left: -11pt; font-weight: bold; color: #b3261e; }
dl { margin: 0 0 4pt; }
dt { display: inline; font-weight: bold; }
dt::after { content: ": "; }
dd { display: inline; margin: 0; }
dd::after { content: ""; display: block; margin-bottom: 1.8pt; }
code { font: 8.6pt Menlo, Consolas, monospace; background: #f1f1f1; padding: 0 1.5pt; border-radius: 1.5pt; }
pre { background: #f6f6f6; border: 0.5pt solid #ccc; border-radius: 2pt; padding: 4pt 6pt; margin: 2pt 0 5pt;
  white-space: pre-wrap; word-break: break-word; orphans: 4; widows: 4; }
pre code { background: none; padding: 0; font-size: 8.2pt; line-height: 1.32; }
table { border-collapse: collapse; width: 100%; margin: 2pt 0 5pt; font-size: 9pt; }
th, td { border: 0.5pt solid #bbb; padding: 2pt 4pt; text-align: left; vertical-align: top; }
th { background: #e9eef4; font-size: 8.4pt; }
tr { break-inside: avoid; }
tr:first-child { break-after: avoid; }
.part + section { border-top: none; padding-top: 0; }
section.keep { break-inside: avoid; }
table.lib td:first-child { width: 20%; }
table.api td:first-child { width: 42%; }
.toc { columns: 2; column-gap: 18pt; font-size: 9.2pt; margin-top: 4pt; }
.toc div { break-inside: avoid; padding: 1.2pt 0; border-bottom: 0.5pt dotted #bbb; }
.toc b { display: inline-block; width: 24pt; }
.note { font-size: 9pt; color: #444; border: 0.5pt solid #bbb; padding: 4pt 6pt; margin: 6pt 0 8pt; }
.cols { columns: 2; column-gap: 16pt; }
.cols > * { break-inside: avoid; }
"""


class Check(HTMLParser):
    def __init__(self):
        super().__init__()
        self.bad, self.stack, self.ids = set(), [], []

    def handle_starttag(self, tag, attrs):
        if tag not in ALLOWED:
            self.bad.add(tag)
        if tag != "br":
            self.stack.append(tag)
        if tag == "section":
            self.ids.append(dict(attrs).get("id"))

    def handle_endtag(self, tag):
        if tag == "br":
            return
        if not self.stack or self.stack[-1] != tag:
            raise SystemExit("unbalanced </%s>, open: %s" % (tag, self.stack[-4:]))
        self.stack.pop()


def load_sections():
    sections = {}
    for path in sorted(glob.glob(os.path.join(SRC, "group_*.html"))):
        text = open(path, encoding="utf-8").read()
        chk = Check()
        chk.feed(text)
        if chk.bad or chk.stack:
            raise SystemExit("%s: bad tags %s, unclosed %s" % (path, chk.bad, chk.stack))
        for m in re.finditer(r'<section class="(lec|asg)" id="([LA]\d+)">.*?</section>', text, re.S):
            sections[m.group(2)] = m.group(0)
    return sections


def title_of(html):
    m = re.search(r"<h2>(.*?)</h2>", html, re.S)
    t = re.sub(r'<span class="tag">.*?</span>', "", m.group(1))
    return re.sub(r"<[^>]+>", "", t).strip()


def main():
    sections = load_sections()
    missing = [k for k in ORDER if k not in sections]
    if missing:
        print("MISSING sections:", missing)
        if "--allow-missing" not in sys.argv:
            sys.exit(1)
    front_path = os.path.join(SRC, "front.html")
    front = open(front_path, encoding="utf-8").read() if os.path.exists(front_path) else ""

    parts = ["<!doctype html><html><head><meta charset='utf-8'><title>COMP 6934 course summary</title><style>",
             CSS, "</style></head><body>"]
    parts.append("<h1>COMP 6934: Introduction to Data Visualization</h1>")
    parts.append("<p class='sub'>One-place revision summary, Lectures 1 to 24 and Assignments 1 to 6</p>")
    parts.append("<div class='toc'>")
    for k in ORDER:
        if k in sections:
            parts.append("<div><b>%s</b> %s</div>" % (k, re.sub(r"^Assignment \d+: ", "", title_of(sections[k]))))
    parts.append("</div>")
    parts.append(front)
    parts.append("<h2 class='part'>Lecture by lecture</h2>")
    for k in ORDER:
        if k in sections:
            parts.append(sections[k])
    parts.append("</body></html>")

    words = len(re.sub(r"<[^>]+>", " ", "".join(parts[4:])).split())
    with tempfile.TemporaryDirectory() as tmp:
        src = os.path.join(tmp, "summary.html")
        with open(src, "w", encoding="utf-8") as fh:
            fh.write("".join(parts))
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                        "--user-data-dir=" + os.path.join(tmp, "profile"),
                        "--print-to-pdf=" + OUT, "file://" + src],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=600)
    print("sections: %d of %d, about %d words -> %s" % (len(sections), len(ORDER), words, OUT))


if __name__ == "__main__":
    main()
