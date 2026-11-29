#!/usr/bin/env python3
"""Build the second mixed 2-digit addition and subtraction worksheet set.

Writes a 50-page student packet and a separate compact answer key into
math/addition-subtraction/. Layout matches scripts/addition_subtraction_2digit.py.
"""

import random

import addition_subtraction_2digit as wp

SEED = 20261129
STUDENT_PDF = wp.OUT_DIR / "addition-subtraction-2-digit-2.pdf"
ANSWER_KEY_PDF = wp.OUT_DIR / "addition-subtraction-2-digit-2-answer-key.pdf"


def build_pages():
    rng = random.Random(SEED)
    set1_pages = wp.build_pages()
    seen = {
        (problem["op"], problem["a"], problem["b"])
        for page in set1_pages
        for problem in page
    }
    pages = []
    for page_index in range(wp.PAGES):
        add_count = 13 if page_index % 2 == 0 else 12
        sub_count = wp.PER_PAGE - add_count
        problems = [wp.make_addition(rng, seen) for _ in range(add_count)]
        problems.extend(wp.make_subtraction(rng, seen) for _ in range(sub_count))
        rng.shuffle(problems)
        if not any(problem["op"] == "+" for problem in problems):
            raise RuntimeError(f"Page {page_index + 1} has no addition problems")
        if not any(problem["op"] == "-" for problem in problems):
            raise RuntimeError(f"Page {page_index + 1} has no subtraction problems")
        pages.append(problems)
    return pages


def main():
    pages = build_pages()
    if len(pages) != wp.PAGES or any(len(page) != wp.PER_PAGE for page in pages):
        raise RuntimeError("Expected 50 pages of 25 problems")
    for page in pages:
        for problem in page:
            a, b = problem["a"], problem["b"]
            if not (10 <= a <= 99 and 10 <= b <= 99):
                raise RuntimeError(f"Not a 2-digit problem: {problem}")
            result = wp.answer_of(problem)
            if not (10 <= result <= 99):
                raise RuntimeError(f"Answer not 2 digits: {problem} -> {result}")
            if problem["op"] not in ("+", "-"):
                raise RuntimeError(f"Unknown operation: {problem}")

    wp.OUT_DIR.mkdir(parents=True, exist_ok=True)
    wp.write_student_packet(STUDENT_PDF, pages)
    key_pages = wp.write_answer_key(ANSWER_KEY_PDF, pages)
    add_total = sum(problem["op"] == "+" for page in pages for problem in page)
    print(f"Wrote {STUDENT_PDF} ({wp.PAGES} pages, {wp.PAGES * wp.PER_PAGE} problems)")
    print(f"Wrote {ANSWER_KEY_PDF} ({key_pages} pages)")
    print(f"{add_total} addition, {wp.PAGES * wp.PER_PAGE - add_total} subtraction")


if __name__ == "__main__":
    main()
