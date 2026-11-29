#!/usr/bin/env python3
"""Build the second single-step 2-digit addition/subtraction word-problem set.

Writes a 20-page student packet (5 problems per page) and a separate
answer key into math/word-problems/. Layout matches
scripts/word_problems_2digit.py. Problems use new numbers and reuse story
templates from set 1 and the fall-and-winter companion. Generation is
deterministic (seed 43).
"""

import random
import re

import word_problems_2digit as wp
from word_problems_2digit_fall_winter import RAW_PROBLEMS as FALL_WINTER_PROBLEMS

STUDENT_PAGES = 20
PROBLEMS_PER_PAGE = wp.PROBLEMS_PER_PAGE
TITLE = "Addition and Subtraction Word Problems"
STUDENT_PDF = wp.OUT_DIR / "addition-subtraction-2-digit-2.pdf"
ANSWER_KEY_PDF = wp.OUT_DIR / "addition-subtraction-2-digit-2-answer-key.pdf"

BASE_PROBLEMS = list(wp.RAW_PROBLEMS) + list(FALL_WINTER_PROBLEMS)

_SET1_KEYS = {(p["a"], p["b"], p["op"]) for p in wp.RAW_PROBLEMS} | {
    (p["a"], p["b"], p["op"]) for p in FALL_WINTER_PROBLEMS
}


def _valid(raw):
    a, b = raw["a"], raw["b"]
    op = raw["op"]
    if not wp.is_two_digit(a) or not wp.is_two_digit(b):
        return False
    final = wp.apply_op(a, op, b)
    if not wp.is_two_digit(final):
        return False
    text = raw["template"].format(a=a, b=b)
    for value in (a, b):
        if not re.search(rf"\b{value}\b", text):
            return False
    return True


def _gen_variant(template_record, used_keys):
    op = template_record["op"]
    for _ in range(50_000):
        if op == "+":
            a = random.randint(10, 89)
            b = random.randint(10, 99 - a)
        else:
            a = random.randint(20, 99)
            b = random.randint(10, a - 10)
        raw = {
            "a": a,
            "op": op,
            "b": b,
            "unit": template_record["unit"],
            "template": template_record["template"],
        }
        key = (a, b, op)
        if key in used_keys or not _valid(raw):
            continue
        used_keys.add(key)
        return raw
    raise RuntimeError("Could not find a valid problem variant")


def build_raw_problems():
    """Return exactly 100 one-step stories with numbers not used in set 1."""
    used_keys = set(_SET1_KEYS)
    random.seed(43)
    raw = []
    idx = 0
    while len(raw) < STUDENT_PAGES * PROBLEMS_PER_PAGE:
        record = BASE_PROBLEMS[idx % len(BASE_PROBLEMS)]
        raw.append(_gen_variant(record, used_keys))
        idx += 1
    return raw


RAW_PROBLEMS = build_raw_problems()


def main():
    problems = wp.build_problems(RAW_PROBLEMS)
    wp.OUT_DIR.mkdir(parents=True, exist_ok=True)
    wp.write_student_packet(STUDENT_PDF, problems, TITLE)
    key_pages = wp.write_answer_key(ANSWER_KEY_PDF, problems, TITLE)
    print(f"Wrote {STUDENT_PDF} ({STUDENT_PAGES} pages, {len(problems)} problems)")
    print(f"Wrote {ANSWER_KEY_PDF} ({key_pages} pages)")


if __name__ == "__main__":
    main()
