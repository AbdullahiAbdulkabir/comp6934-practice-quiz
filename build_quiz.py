"""Build the practice pages from the question JSON files.

  exam  questions_v2/  -> quiz.html   (exam-style set, in the style of the course quizzes)
  bank  questions/     -> bank.html   (the first, larger drill bank) and question_bank.md
  past  past_quizzes/  -> past_quizzes/past_quizzes.html (real quiz questions, kept out of git)

Run:  python3 build_quiz.py [exam] [bank] [past]   (default: all three)
      add --pdf to also write the printable PDFs (needs Google Chrome)
"""
import glob
import hashlib
import html as htmllib
import json
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))

TITLES = {
    "L1": "Introduction", "L2": "Matplotlib", "L3": "Line, scatter and bar plots", "L4": "Data, tidy data",
    "L5": "Matplotlib customizations", "L6": "Seaborn", "L7": "Histograms, box and violin plots",
    "L8": "Hierarchical plots", "L9": "Visualization design process", "L10": "Flow plots",
    "L11": "Radar and polar plots", "L12": "Rug, strip, swarm, boxen plots", "L13": "Kernel density estimation",
    "L14": "Colour", "L15": "Annotations", "L16": "Heat and cluster maps", "L17": "Infographics",
    "L18": "Interactivity", "L19": "Plotly Express", "L20": "Plotly Dash", "L21": "ipywidgets",
    "L22": "Spatial data", "L23": "Composition and finishing touches", "L24": "Vector graphics",
    "A1": "Assignment 1", "A2": "Assignment 2", "A3": "Assignment 3", "A4": "Assignment 4",
    "A5": "Assignment 5", "A6": "Assignment 6",
}
BANNED = re.compile(r"\b(all|none) of the above\b|\bboth [a-f] and [a-f]\b", re.I)


def check(q, where):
    problems = []
    for key in ("lecture", "type", "stem", "options", "answer", "explanation"):
        if key not in q:
            return ["missing " + key]
    if q["lecture"] not in TITLES:
        problems.append("unknown lecture %r" % q["lecture"])
    opts, ans = q["options"], q["answer"]
    if not isinstance(opts, list) or not isinstance(ans, list):
        return ["options/answer not lists"]
    if len(set(o.strip().lower() for o in opts)) != len(opts):
        problems.append("duplicate options")
    if any((not isinstance(a, int)) or a < 0 or a >= len(opts) for a in ans) or len(set(ans)) != len(ans):
        problems.append("bad answer indices")
    if q["type"] == "mc":
        if len(opts) != 4 or len(ans) != 1:
            problems.append("mc needs 4 options and 1 answer")
    elif q["type"] == "ms":
        if not (4 <= len(opts) <= 6) or not (1 <= len(ans) <= len(opts)):
            problems.append("ms needs 4-6 options and 1 to all of them correct")
    else:
        problems.append("unknown type")
    if any(BANNED.search(o) for o in opts):
        problems.append("banned option wording")
    if not q["stem"].strip() or not q["explanation"].strip():
        problems.append("empty stem or explanation")
    return problems


CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

PRINT_CSS = """
@page { size: Letter; margin: 18mm 16mm 18mm 16mm;
  @bottom-center { content: counter(page); font: 9pt Helvetica, Arial, sans-serif; color: #666; } }
* { box-sizing: border-box; }
body { font: 10.5pt/1.42 Helvetica, Arial, sans-serif; color: #111; margin: 0; }
h1 { font-size: 22pt; margin: 0 0 4pt; }
h2 { font-size: 14pt; margin: 0 0 10pt; padding-bottom: 3pt; border-bottom: 1.5pt solid #111; break-after: avoid; }
.part { break-before: page; }
.lec { break-before: page; }
.lec.first { break-before: avoid; }
.cover p { margin: 4pt 0; color: #333; }
.toc { margin-top: 14pt; columns: 2; column-gap: 24pt; font-size: 10pt; }
.toc div { display: flex; justify-content: space-between; border-bottom: 0.5pt dotted #999; padding: 2pt 0; break-inside: avoid; }
.q { break-inside: avoid; margin: 0 0 11pt; }
.stem { font-weight: 600; white-space: pre-wrap; }
.num { display: inline-block; min-width: 26pt; }
.ms { font-weight: 400; font-style: italic; color: #444; }
pre { font: 8.6pt/1.35 Menlo, Consolas, monospace; background: #f1f1ee; border: 0.5pt solid #ccc; border-radius: 3pt;
  padding: 5pt 7pt; margin: 4pt 0 4pt 26pt; white-space: pre-wrap; word-break: break-word; }
ol.opts { list-style: none; margin: 3pt 0 0 26pt; padding: 0; }
ol.opts li { margin: 1.5pt 0; padding-left: 17pt; text-indent: -17pt; white-space: pre-wrap; }
ol.opts b { display: inline-block; width: 17pt; text-indent: 0; font-weight: 600; }
.a { break-inside: avoid; margin: 0 0 7pt; padding-left: 26pt; text-indent: -26pt; }
.a .num { text-indent: 0; font-weight: 600; }
.a .key { font-weight: 700; }
.a .src { color: #555; font-size: 9pt; }
"""


def write_pdf(questions, out_path, title="COMP 6934 practice question bank", intro=""):
    e = htmllib.escape
    order = lambda l: (0 if l[0] == "L" else 100) + int(l[1:])
    lecs = sorted({q["lecture"] for q in questions}, key=order)
    counts = {l: sum(1 for q in questions if q["lecture"] == l) for l in lecs}
    n_ms = sum(1 for q in questions if q["type"] == "ms")
    parts = ["<!DOCTYPE html><html lang='en'><head><meta charset='utf-8'><title>%s</title>" % e(title),
             "<style>%s%s</style></head><body>" % (PRINT_CSS, "" if len(questions) > 500 else ".lec { break-before: auto; margin-top: 14pt; }" + ("" if len(questions) <= 150 else " @page { margin: 14mm 14mm 15mm 14mm; } body { font-size: 9.6pt; line-height: 1.33; } .q { margin-bottom: 8pt; } ol.opts li { margin: 0.5pt 0; }")),
             "<div class='cover'><h1>%s</h1>" % e(title),
             "<p>Introduction to Data Visualization. %s</p>" % e(intro),
             "<p>%d questions: %d with one answer and %d select-all-that-apply. Part 1 has the questions; Part 2 has the answer key with explanations, using the same numbers.</p>"
             % (len(questions), len(questions) - n_ms, n_ms),
             "<div class='toc'>"]
    start = 1
    for l in lecs:
        parts.append("<div><span><b>%s</b> %s</span><span>%d to %d</span></div>" % (l, e(TITLES[l]), start, start + counts[l] - 1))
        start += counts[l]
    parts.append("</div></div>")

    for part, title in ((1, "Part 1: Questions"), (2, "Part 2: Answer key")):
        parts.append("<div class='part'><h1>%s</h1></div>" % title)
        cur, first = None, True
        for n, q in enumerate(questions, 1):
            if q["lecture"] != cur:
                if cur is not None:
                    parts.append("</div>")
                cur = q["lecture"]
                parts.append("<div class='lec%s'><h2>%s %s</h2>" % (" first" if first else "", cur, e(TITLES[cur])))
                first = False
            if part == 1:
                parts.append("<div class='q'><div class='stem'><span class='num'>%d.</span>%s%s</div>"
                             % (n, e(q["stem"]), " <span class='ms'>(select all that apply)</span>" if q["type"] == "ms" else ""))
                if q.get("code"):
                    parts.append("<pre>%s</pre>" % e(q["code"]))
                parts.append("<ol class='opts'>%s</ol></div>" % "".join(
                    "<li><b>%s</b>%s</li>" % ("ABCDEF"[i], e(o)) for i, o in enumerate(q["options"])))
            else:
                parts.append("<div class='a'><span class='num'>%d.</span><span class='key'>%s</span>. %s%s</div>" % (
                    n, ", ".join("ABCDEF"[i] for i in q["answer"]), e(q["explanation"]),
                    " <span class='src'>[%s]</span>" % e(q["source"]) if q.get("source") else ""))
        parts.append("</div>")
    parts.append("</body></html>")

    with tempfile.TemporaryDirectory() as tmp:
        src = os.path.join(tmp, "bank.html")
        with open(src, "w", encoding="utf-8") as fh:
            fh.write("".join(parts))
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                        "--user-data-dir=" + os.path.join(tmp, "profile"),
                        "--print-to-pdf=" + out_path, "file://" + src],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=600)


SETS = [
    dict(key="exam", src="questions_v2/group_*.json", out="quiz.html", store="comp6934-exam-v2",
         title="COMP 6934 exam-style practice", pdf="exam_style_questions.pdf", md=None,
         sub="Written in the style of the course quizzes: four options, one answer or select all that apply (one to four correct, all or nothing). Lectures 1 to 24 and Assignments 1 to 6.",
         nav='<a href="bank.html">Larger drill bank (985 questions, more code detail)</a>'),
    dict(key="bank", src="questions/group_*.json", out="bank.html", store="comp6934-practice-v1",
         title="COMP 6934 drill bank", pdf="question_bank.pdf", md="question_bank.md",
         sub="The first, larger set: more detail and more code than the course quizzes ask for. Lectures 1 to 24 and Assignments 1 to 6.",
         nav='<a href="quiz.html">Exam-style practice (closer to the real quizzes)</a>'),
    dict(key="past", src="past_quizzes/quizzes.json", out="past_quizzes/past_quizzes.html", store="comp6934-past-v1",
         title="COMP 6934 past quizzes", pdf="past_quizzes/past_quizzes.pdf", md=None,
         sub="The real questions from Quizzes 1 to 10 with the correct answers, for private revision.",
         nav='<a href="../quiz.html">Exam-style practice</a>'),
]


def load(pattern, by_stem=False):
    questions, seen, ids, bad = [], set(), set(), 0
    for path in sorted(glob.glob(os.path.join(HERE, pattern))):
        with open(path, encoding="utf-8") as fh:
            data = json.load(fh)
        for n, q in enumerate(data):
            if isinstance(q.get("options"), list):
                q["options"] = [o.strip() if isinstance(o, str) else o for o in q["options"]]
            problems = check(q, path)
            if problems:
                bad += 1
                print("SKIP %s #%d: %s" % (os.path.basename(path), n, "; ".join(problems)))
                continue
            skey = re.sub(r"\W+", " ", q["stem"].lower()).strip()
            key = skey if by_stem else re.sub(r"\W+", " ", (q["stem"] + " " + " ".join(sorted(q["options"]))).lower()).strip()
            if key in seen:
                bad += 1
                print("SKIP %s #%d: duplicate question" % (os.path.basename(path), n))
                continue
            seen.add(key)
            q = {k: q.get(k) for k in ("lecture", "topic", "type", "stem", "code", "options", "answer", "explanation", "source")}
            q["source"] = q["source"] or q["topic"]
            q["answer"] = sorted(q["answer"])
            qid = q["lecture"] + "-" + hashlib.sha1(skey.encode()).hexdigest()[:10]
            if qid in ids:
                qid = q["lecture"] + "-" + hashlib.sha1(key.encode()).hexdigest()[:10]
            ids.add(qid)
            q["id"] = qid
            questions.append(q)
    order = lambda l: (0 if l[0] == "L" else 100) + int(l[1:])
    questions.sort(key=lambda q: order(q["lecture"]))
    return questions, bad


def write_md(questions, path, title):
    lines, key = ["# " + title, ""], ["", "# Answer key", ""]
    cur = None
    for n, q in enumerate(questions, 1):
        if q["lecture"] != cur:
            cur = q["lecture"]
            lines += ["", "## %s %s" % (cur, TITLES[cur]), ""]
            key += ["", "## %s %s" % (cur, TITLES[cur]), ""]
        lines.append("**%d.** %s%s" % (n, q["stem"], "" if q["type"] == "mc" else "  *(select all that apply)*"))
        if q.get("code"):
            lines += ["", "```python", q["code"], "```"]
        lines.append("")
        for i, o in enumerate(q["options"]):
            lines.append("- %s) %s" % ("ABCDEF"[i], o))
        lines.append("")
        key.append("**%d.** %s. %s" % (n, ", ".join("ABCDEF"[i] for i in q["answer"]), q["explanation"]))
        key.append("")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines + key))


def main():
    with open(os.path.join(HERE, "quiz_template.html"), encoding="utf-8") as fh:
        template = fh.read()
    only = [a for a in sys.argv[1:] if not a.startswith("--")]
    order = lambda l: (0 if l[0] == "L" else 100) + int(l[1:])
    for st in SETS:
        if only and st["key"] not in only:
            continue
        questions, bad = load(st["src"], by_stem=(st["key"] == "bank"))
        if not questions:
            print("[%s] no questions found at %s, skipped" % (st["key"], st["src"]))
            continue
        blob = json.dumps(questions, ensure_ascii=False).replace("</", "<\\/")
        html = template.replace("/*__QUESTIONS__*/[]", blob).replace("/*__TITLES__*/{}", json.dumps(TITLES))
        for old, new in (("COMP 6934 practice questions", st["title"]),
                         ("'comp6934-practice-v1'", "'%s'" % st["store"]),
                         ("Introduction to Data Visualization, Lectures 1 to 24 and Assignments 1 to 6.", st["sub"]),
                         ('<span id="totals"></span></p>', '<span id="totals"></span></p>\n    <p class="sub">%s</p>' % st["nav"])):
            assert old in html, old
            html = html.replace(old, new)
        with open(os.path.join(HERE, st["out"]), "w", encoding="utf-8") as fh:
            fh.write(html)
        if st["md"]:
            write_md(questions, os.path.join(HERE, st["md"]), st["title"])
        if "--pdf" in sys.argv:
            write_pdf(questions, os.path.join(HERE, st["pdf"]), st["title"], st["sub"])
            print("[%s] wrote %s" % (st["key"], st["pdf"]))
        counts, nans = {}, {}
        for q in questions:
            c = counts.setdefault(q["lecture"], [0, 0])
            c[0 if q["type"] == "mc" else 1] += 1
            if q["type"] == "ms":
                nans[len(q["answer"])] = nans.get(len(q["answer"]), 0) + 1
        print("[%s] %s: %d questions (%d skipped), %d one-answer, select-all by number correct: %s" % (
            st["key"], st["out"], len(questions), bad, sum(c[0] for c in counts.values()), dict(sorted(nans.items()))))
        print("     " + "  ".join("%s:%d" % (l, sum(counts[l])) for l in sorted(counts, key=order)))
        missing = [l for l in TITLES if l not in counts]
        if missing and st["key"] != "past":
            print("     NO QUESTIONS YET FOR:", ", ".join(missing))


if __name__ == "__main__":
    sys.exit(main())
