#!/usr/bin/env python3
"""Validate inline quiz blocks in Markdown sources and built HTML.

Usage: check_quizzes.py PATH...   (files or directories; scans *.md and *.html)
Exit 0 and print a summary if every quiz is valid, else print file:line: message and exit 1.
"""
import json
import math
import re
import sys
from pathlib import Path

BLOCK = re.compile(r'<script type="application/json" class="quiz">(.*?)</script>', re.S)
# Any script tag with class quiz; each must also match BLOCK exactly, or it would be skipped silently.
LOOSE = re.compile(r"""<script\b[^>]*\bclass=["']?quiz\b[^>]*>""")


def is_text(v):
    return isinstance(v, str) and v.strip() != ""


def is_int(v):
    return isinstance(v, int) and not isinstance(v, bool)


def question_errors(q):
    if not isinstance(q, dict):
        return ["question is not an object"]
    errs = []
    if not is_text(q.get("q")):
        errs.append("missing 'q'")
    if "marks" in q:
        m = q["marks"]
        if isinstance(m, bool) or not isinstance(m, (int, float)) or m <= 0:
            errs.append("'marks' must be a number > 0")
    t = q.get("type")
    if t == "mcq":
        opts = q.get("options")
        if not (isinstance(opts, list) and len(opts) >= 2 and all(is_text(o) for o in opts)):
            errs.append("mcq needs 'options': a list of 2+ strings")
        elif not (is_int(q.get("answer")) and 0 <= q["answer"] < len(opts)):
            errs.append("mcq 'answer' must be an index into 'options'")
    elif t == "tf":
        if not isinstance(q.get("answer"), bool):
            errs.append("tf 'answer' must be true or false")
    elif t == "open":
        if not is_text(q.get("model")):
            errs.append("open question needs 'model'")
    elif t == "num":
        errs += num_errors(q)
    else:
        errs.append(f"unknown type {t!r}")
    if t in ("mcq", "tf", "num") and not is_text(q.get("why")):
        errs.append(f"{t} question needs 'why'")
    if "part" in q and q["part"] not in ("S", "N"):
        errs.append("'part' must be \"S\" or \"N\"")
    if any(CONTROL.search(s) for s in strings(q)):
        errs.append("control character in text (single backslash in TeX? write \\\\frac, not \\frac)")
    return errs


CONTROL = re.compile(r"[\x00-\x1f]")


def strings(v):
    """Every string inside a question, however nested."""
    if isinstance(v, str):
        yield v
    elif isinstance(v, dict):
        for x in v.values():
            yield from strings(x)
    elif isinstance(v, list):
        for x in v:
            yield from strings(x)


def is_num(v):
    if isinstance(v, bool):
        return False
    return isinstance(v, int) or (isinstance(v, float) and math.isfinite(v))  # huge ints overflow isfinite


def num_errors(q):
    a = q.get("answer")
    if not is_num(a):
        return ["num 'answer' must be a finite number"]
    errs = []
    for k in ("rtol", "atol"):
        if k in q and not (is_num(q[k]) and q[k] >= 0):
            errs.append(f"num '{k}' must be a number >= 0")
    if "unit" in q and not isinstance(q["unit"], str):
        errs.append("num 'unit' must be a string")
    # Default rtol 0.01 would accept ACK 12001 ± 120: integers this big must choose a tolerance.
    if (isinstance(a, int) or a.is_integer()) and abs(a) >= 100 and "rtol" not in q:
        errs.append("num integer answer >= 100 needs an explicit 'rtol' (e.g. rtol 0, atol 0.5)")
    if a == 0 and not (is_num(q.get("atol")) and q["atol"] > 0):
        errs.append("num answer 0 needs 'atol' > 0")
    elif not errs and max(q.get("atol", 0), q.get("rtol", 0.01) * abs(a)) <= 0:
        errs.append("num tolerance is zero (rtol 0 needs an 'atol' > 0)")
    if "options" in q:
        errs.append("num question must not have 'options'")
    return errs


def check_file(path):
    """Return (errors, quiz_count, question_count) for one file."""
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, ValueError) as e:
        return [f"{path}: cannot read: {e}"], 0, 0
    errors, quizzes, questions = [], 0, 0
    strict_starts = {m.start() for m in BLOCK.finditer(text)}
    for m in LOOSE.finditer(text):
        if m.start() not in strict_starts:
            line = text.count("\n", 0, m.start()) + 1
            errors.append(f'{path}:{line}: quiz tag must be exactly <script type="application/json" class="quiz">')
    for m in BLOCK.finditer(text):
        line = text.count("\n", 0, m.start()) + 1
        body = m.group(1)
        where = f"{path}:{line}"
        quizzes += 1
        if path.suffix == ".md":
            if re.search(r"\n[ \t]*\n", body):
                errors.append(f"{where}: blank line inside quiz block")
            if "<" in body or "&" in body:
                errors.append(f"{where}: raw '<' or '&' in quiz block (use \\u003c / \\u0026)")
        try:
            data = json.loads(body)
        except json.JSONDecodeError as e:
            errors.append(f"{where}: invalid JSON: {e}")
            continue
        if not isinstance(data, list) or not data:
            errors.append(f"{where}: quiz must be a non-empty list")
            continue
        questions += len(data)
        for i, q in enumerate(data, 1):
            errors += [f"{where}: question {i}: {e}" for e in question_errors(q)]
    return errors, quizzes, questions


def main(paths):
    files = []
    for p in map(Path, paths):
        if not p.exists():
            print(f"{p}: no such file or directory")
            return 2
        files += sorted(f for ext in ("*.md", "*.html") for f in p.rglob(ext)) if p.is_dir() else [p]
    errors, quizzes, questions = [], 0, 0
    for f in files:
        e, nq, nqs = check_file(f)
        errors += e
        quizzes += nq
        questions += nqs
    if errors:
        print("\n".join(errors))
        return 1
    print(f"{quizzes} quizzes, {questions} questions OK")
    return 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1:]))
