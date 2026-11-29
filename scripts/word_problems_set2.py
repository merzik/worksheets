#!/usr/bin/env python3
"""Build the second multi-step 3-digit addition/subtraction word-problem set.

Writes a 20-page student packet (5 problems per page) and a separate
answer key into math/word-problems/. Layout matches scripts/word_problems.py.
Problems use new numbers and reuse story templates from the first set and
the fall-and-winter companion; generation is deterministic (seed 42).
"""

import random
import re

import word_problems as wp
from word_problems_fall_winter import RAW_PROBLEMS as FALL_WINTER_PROBLEMS

STUDENT_PAGES = 20
PROBLEMS_PER_PAGE = wp.PROBLEMS_PER_PAGE
TITLE = "Addition and Subtraction Word Problems"
STUDENT_PDF = wp.OUT_DIR / "addition-subtraction-3-digit-multistep-2.pdf"
ANSWER_KEY_PDF = wp.OUT_DIR / "addition-subtraction-3-digit-multistep-2-answer-key.pdf"

BASE_PROBLEMS = list(wp.RAW_PROBLEMS) + list(FALL_WINTER_PROBLEMS)

_SET1_KEYS = {
    (p["a"], p["b"], p["c"], p["op1"], p["op2"]) for p in wp.RAW_PROBLEMS
}


def _valid(raw):
    a, b, c = raw["a"], raw["b"], raw["c"]
    op1, op2 = raw["op1"], raw["op2"]
    for value in (a, b, c):
        if not isinstance(value, int) or not 0 <= value <= 999:
            return False
    mid = wp.apply_op(a, op1, b)
    final = wp.apply_op(mid, op2, c)
    for value in (mid, final):
        if not 0 <= value <= 999:
            return False
    text = raw["template"].format(a=a, b=b, c=c)
    for value in (a, b, c):
        if not re.search(rf"\b{value}\b", text):
            return False
    return True


def _gen_variant(template_record, used_keys):
    op1, op2 = template_record["op1"], template_record["op2"]
    for _ in range(50_000):
        a = random.randint(50, 950)
        b = random.randint(20, 400)
        c = random.randint(20, 400)
        raw = {
            "a": a,
            "op1": op1,
            "b": b,
            "op2": op2,
            "c": c,
            "unit": template_record["unit"],
            "template": template_record["template"],
        }
        key = (a, b, c, op1, op2)
        if key in used_keys or not _valid(raw):
            continue
        used_keys.add(key)
        return raw
    raise RuntimeError("Could not find a valid problem variant")


def build_raw_problems():
    """Return exactly 100 two-step stories with numbers not used in set 1."""
    used_keys = set(_SET1_KEYS)
    random.seed(42)
    raw = []
    idx = 0
    while len(raw) < STUDENT_PAGES * PROBLEMS_PER_PAGE:
        record = BASE_PROBLEMS[idx % len(BASE_PROBLEMS)]
        raw.append(_gen_variant(record, used_keys))
        idx += 1
    return raw


RAW_PROBLEMS = build_raw_problems()


def main():
    wp.STUDENT_PAGES = STUDENT_PAGES
    problems = wp.build_problems(RAW_PROBLEMS)
    wp.OUT_DIR.mkdir(parents=True, exist_ok=True)
    wp.write_student_packet(STUDENT_PDF, problems, TITLE)
    key_pages = wp.write_answer_key(ANSWER_KEY_PDF, problems, TITLE)
    print(f"Wrote {STUDENT_PDF} ({STUDENT_PAGES} pages, {len(problems)} problems)")
    print(f"Wrote {ANSWER_KEY_PDF} ({key_pages} pages)")


if __name__ == "__main__":
    main()