"""Merge questions/group_*.json into quiz.html and a printable question bank.

Run:  python3 build_quiz.py
"""
import glob
import hashlib
import json
import os
import re
import sys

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
        if not (4 <= len(opts) <= 6) or not (2 <= len(ans) <= 4) or len(ans) >= len(opts):
            problems.append("ms needs 4-6 options, 2-4 answers, and at least one wrong option")
    else:
        problems.append("unknown type")
    if any(BANNED.search(o) for o in opts):
        problems.append("banned option wording")
    if not q["stem"].strip() or not q["explanation"].strip():
        problems.append("empty stem or explanation")
    return problems


def main():
    questions, seen, bad = [], set(), 0
    for path in sorted(glob.glob(os.path.join(HERE, "questions", "group_*.json"))):
        with open(path, encoding="utf-8") as fh:
            data = json.load(fh)
        for n, q in enumerate(data):
            problems = check(q, path)
            if problems:
                bad += 1
                print("SKIP %s #%d: %s" % (os.path.basename(path), n, "; ".join(problems)))
                continue
            key = re.sub(r"\W+", " ", q["stem"].lower()).strip()
            if key in seen:
                bad += 1
                print("SKIP %s #%d: duplicate stem" % (os.path.basename(path), n))
                continue
            seen.add(key)
            q = {k: q.get(k) for k in ("lecture", "topic", "type", "stem", "code", "options", "answer", "explanation", "source")}
            q["answer"] = sorted(q["answer"])
            q["id"] = q["lecture"] + "-" + hashlib.sha1(key.encode()).hexdigest()[:10]
            questions.append(q)

    order = lambda l: (0 if l[0] == "L" else 100) + int(l[1:])
    questions.sort(key=lambda q: order(q["lecture"]))

    with open(os.path.join(HERE, "quiz_template.html"), encoding="utf-8") as fh:
        html = fh.read()
    blob = json.dumps(questions, ensure_ascii=False).replace("</", "<\\/")
    html = html.replace("/*__QUESTIONS__*/[]", blob).replace("/*__TITLES__*/{}", json.dumps(TITLES))
    with open(os.path.join(HERE, "quiz.html"), "w", encoding="utf-8") as fh:
        fh.write(html)

    # Printable bank: questions first, answer key with explanations after.
    lines, key = ["# COMP 6934 practice question bank", ""], ["", "# Answer key", ""]
    cur = None
    for n, q in enumerate(questions, 1):
        if q["lecture"] != cur:
            cur = q["lecture"]
            lines += ["", "## %s %s" % (cur, TITLES[cur]), ""]
            key += ["", "## %s %s" % (cur, TITLES[cur]), ""]
        lines.append("**%d.** %s%s" % (n, q["stem"], "" if q["type"] == "mc" else "  *(multi-select)*"))
        if q.get("code"):
            lines += ["", "```python", q["code"], "```"]
        lines.append("")
        for i, o in enumerate(q["options"]):
            lines.append("- %s) %s" % ("ABCDEF"[i], o))
        lines.append("")
        key.append("**%d.** %s. %s" % (n, ", ".join("ABCDEF"[i] for i in q["answer"]), q["explanation"]))
        key.append("")
    with open(os.path.join(HERE, "question_bank.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines + key))

    counts = {}
    for q in questions:
        c = counts.setdefault(q["lecture"], [0, 0])
        c[0 if q["type"] == "mc" else 1] += 1
    for l in sorted(counts, key=order):
        print("%-4s %3d mc %3d ms  %s" % (l, counts[l][0], counts[l][1], TITLES[l]))
    print("TOTAL %d questions (%d skipped)" % (len(questions), bad))
    missing = [l for l in TITLES if l not in counts]
    if missing:
        print("NO QUESTIONS YET FOR:", ", ".join(missing))


if __name__ == "__main__":
    sys.exit(main())
