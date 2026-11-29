#!/usr/bin/env python3
"""Build character, setting, and order packets for grades 1 through 5.

Each student page is one story on the top half. The bottom half asks
who the main character is, what the setting is, and then has the student
number four events in the order they happened. A compact answer key is
written beside each packet.
"""

import copy
import random
import re
import sys
from pathlib import Path

from reportlab.lib.pagesizes import letter
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfgen import canvas

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))

OUT_ROOT = ROOT / "reading-comp"
STUDENT_NAME = "character-setting-order.pdf"
KEY_NAME = "character-setting-order-answer-key.pdf"

PAGE_W, PAGE_H = letter
LEFT = 40
RIGHT = 40
PASSAGE_COUNT = 30
STORY_TOP = 714
STORY_BOTTOM = 420
STORY_H = STORY_TOP - STORY_BOTTOM
QUESTION_TOP = 390
MC_H = 107
ORDER_H = 132
QUESTION_GAP = 6
LETTERS = "ABCD"
ORDER_ROW = 22
ORDER_BLANK = 32

STOP = {
    "that", "this", "with", "from", "they", "have", "were", "when", "then",
    "them", "than", "your", "what", "said", "into", "onto", "over", "after",
    "before", "there", "their", "about", "would", "could", "which", "while",
    "where", "been", "each", "just", "like", "more", "some", "very", "went",
    "came", "back", "down", "also", "only", "other", "first", "next", "last",
    "again", "under", "still", "because", "around", "through", "another",
}


def wrap_text(text, font, size, width):
    lines = []
    current = ""
    for word in text.split():
        trial = word if not current else f"{current} {word}"
        if pdfmetrics.stringWidth(trial, font, size) <= width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def passage_lines(text, size, width):
    lines = []
    for index, paragraph in enumerate(text.strip().split("\n\n")):
        if index:
            lines.append("")
        lines.extend(wrap_text(paragraph.replace("\n", " "), "Helvetica", size, width))
    return lines


def content_width():
    return PAGE_W - LEFT - RIGHT


def story_line_target(font_size):
    leading = font_size + 5
    inner = STORY_H - 22 - font_size
    return int(inner / leading) + 1


def content_words(text):
    cleaned = text.replace("'", "").replace("\u2019", "")
    words = re.findall(r"[a-z]+", cleaned.lower())
    return [word for word in words if len(word) >= 4 and word not in STOP]


def setting_words(setting):
    return [word for word in re.findall(r"[a-z]+", setting.lower()) if len(word) >= 4]


def contains_word(text, word):
    return re.search(rf"\b{re.escape(word)}\b", text) is not None


def place_answers(passages, seed):
    """Spread correct answers across A-D, and shuffle the other choices."""
    rng = random.Random(seed)
    count = len(passages)
    for question_index in range(2):
        letters = []
        for letter_index, letter in enumerate(LETTERS):
            extra = 1 if letter_index < count % 4 else 0
            letters.extend([letter] * (count // 4 + extra))
        rng.shuffle(letters)
        for passage, letter in zip(passages, letters):
            question = passage["questions"][question_index]
            wrongs = question["wrongs"][:]
            rng.shuffle(wrongs)
            choices = [None, None, None, None]
            slot = LETTERS.index(letter)
            choices[slot] = question["correct"]
            wrong_index = 0
            for index in range(4):
                if choices[index] is None:
                    choices[index] = wrongs[wrong_index]
                    wrong_index += 1
            question["choices"] = choices
            question["answer"] = letter
    _break_uniform_rows(passages)


def _break_uniform_rows(passages):
    for index, passage in enumerate(passages):
        answers = [question["answer"] for question in passage["questions"]]
        if len(set(answers)) != 1:
            continue
        for other in range(len(passages)):
            if other == index:
                continue
            other_questions = passages[other]["questions"]
            if other_questions[1]["answer"] == answers[1]:
                continue
            swapped = [question["answer"] for question in other_questions]
            swapped[1] = answers[1]
            if len(set(swapped)) == 1:
                continue
            first = passage["questions"][1]
            second = other_questions[1]
            first["answer"], second["answer"] = second["answer"], first["answer"]
            _pin_correct(first)
            _pin_correct(second)
            break


def _pin_correct(question):
    slot = LETTERS.index(question["answer"])
    current = question["choices"].index(question["correct"])
    if current == slot:
        return
    question["choices"][slot], question["choices"][current] = (
        question["choices"][current],
        question["choices"][slot],
    )


def place_events(passages, seed):
    """Print the four events out of story order."""
    rng = random.Random(seed)
    for passage in passages:
        order = [0, 1, 2, 3]
        rng.shuffle(order)
        if order == [0, 1, 2, 3]:
            order[0], order[1] = order[1], order[0]
        passage["printed"] = [
            {"number": index + 1, "text": passage["events"][index]}
            for index in order
        ]


def validate(passages, spec):
    errors = []
    label = spec["label"]
    font_size = spec["font_size"]
    question_size = spec["question_size"]
    if len(passages) != PASSAGE_COUNT:
        errors.append(f"{label}: expected {PASSAGE_COUNT} passages, got {len(passages)}")
        return errors

    width = content_width()
    text_width = width - 16
    target = story_line_target(font_size)
    line_counts = []
    titles = set()
    longest_correct = 0

    for number, passage in enumerate(passages, start=1):
        title = passage["title"]
        where = f"{label} {number} {title!r}"
        if title in titles:
            errors.append(f"{where} repeats a title")
        titles.add(title)
        if not _fits(title, "Helvetica-Bold", 16, width - 170):
            errors.append(f"{where} title is too long for the header")
        if not contains_word(passage["text"], passage["character"]):
            errors.append(f"{where} does not name {passage['character']}")
        named = [
            name for name in passage["questions"][0]["wrongs"]
            if contains_word(passage["text"], name)
        ]
        if len(named) < 2:
            errors.append(f"{where} needs 2 other character names in the story")
        paragraphs = [part for part in passage["text"].split("\n\n") if part.strip()]
        if not 2 <= len(paragraphs) <= 4:
            errors.append(f"{where} has {len(paragraphs)} paragraphs (need 2-4)")
        lines = passage_lines(passage["text"], font_size, text_width)
        line_counts.append(len(lines))
        if not target - 4 <= len(lines) <= target + 1:
            errors.append(
                f"{where} wraps to {len(lines)} lines (need {target - 4}-{target + 1})"
            )
        story_words = set(content_words(passage["text"]))
        needed = setting_words(passage["setting"])
        if not needed:
            errors.append(f"{where} setting needs a content word")
        elif any(word not in story_words for word in needed):
            missing = [word for word in needed if word not in story_words]
            errors.append(f"{where} setting word missing: {', '.join(missing)}")
        for wrong in passage["questions"][1]["wrongs"]:
            wrong_needed = setting_words(wrong)
            if wrong_needed and all(word in story_words for word in wrong_needed):
                errors.append(f"{where} wrong setting also appears: {wrong}")
        if len(passage["questions"]) != 2:
            errors.append(f"{where} needs 2 multiple-choice questions")
            continue
        for q_index, question in enumerate(passage["questions"], start=1):
            stem = question["stem"].strip()
            if not stem.endswith("?"):
                errors.append(f"{where} question {q_index} does not end with ?")
            choices = question["choices"]
            if len(choices) != 4 or len(set(choices)) != 4:
                errors.append(f"{where} question {q_index} needs 4 different choices")
                continue
            if question["correct"] not in choices:
                errors.append(f"{where} question {q_index} lost its correct choice")
            if question["answer"] not in LETTERS:
                errors.append(f"{where} question {q_index} has a bad answer letter")
            pinned = choices[LETTERS.index(question["answer"])]
            if pinned != question["correct"]:
                errors.append(f"{where} question {q_index} key does not match {pinned!r}")
            stem_lines = wrap_text(
                f"{q_index}. {stem}", "Helvetica-Bold", question_size, text_width - 8
            )
            if len(stem_lines) > 1:
                errors.append(f"{where} question {q_index} stem wraps past 1 line")
            if _mc_height(len(stem_lines), question_size) > MC_H:
                errors.append(f"{where} question {q_index} does not fit in its box")
            choice_width = text_width - 62
            for letter, choice in zip(LETTERS, choices):
                if not _fits(choice, "Helvetica", question_size, choice_width):
                    errors.append(
                        f"{where} choice {letter} does not fit on one line: {choice}"
                    )
            lengths = [len(choice) for choice in choices]
            correct_len = len(question["correct"])
            others = [len(choice) for choice in choices if choice != question["correct"]]
            if others and correct_len >= max(others) + 10:
                longest_correct += 1
        order_stem = "3. Number these in the order they happened in the story."
        order_lines = wrap_text(order_stem, "Helvetica-Bold", question_size, text_width - 8)
        if len(order_lines) > 1:
            errors.append(f"{where} order direction wraps past 1 line")
        if _order_height(len(order_lines), question_size) > ORDER_H:
            errors.append(f"{where} order box does not fit")
        numbers = [item["number"] for item in passage["printed"]]
        if sorted(numbers) != [1, 2, 3, 4]:
            errors.append(f"{where} event numbers are {numbers}")
        if numbers == [1, 2, 3, 4]:
            errors.append(f"{where} events are already in order")
        event_width = text_width - 56
        for item in passage["printed"]:
            if not _fits(item["text"], "Helvetica", question_size, event_width):
                errors.append(f"{where} event does not fit on one line: {item['text']}")
            shared = set(content_words(item["text"])) & story_words
            if not shared:
                errors.append(
                    f"{where} event does not share a content word: {item['text']}"
                )

    if line_counts:
        longest = max(line_counts)
        leading = _leading_for(font_size, longest)
        if leading < font_size + 3:
            errors.append(
                f"{label}: longest story needs leading {leading:.1f} "
                f"(minimum is {font_size + 3})"
            )
        shortest = min(line_counts)
        used = _text_height(font_size, shortest, leading)
        if used < STORY_H * 0.78:
            errors.append(
                f"{label}: shortest story fills only {used / STORY_H:.0%} of the half page"
            )
    if longest_correct:
        errors.append(
            f"{label}: {longest_correct} correct choices are 10 or more "
            "characters longer than every wrong choice"
        )
    return errors


def _fits(text, font, size, width):
    return pdfmetrics.stringWidth(text, font, size) <= width


def _text_height(font_size, line_count, leading):
    if line_count <= 0:
        return 0
    return 10 + font_size + (line_count - 1) * leading + 12


def _leading_for(font_size, line_count):
    if line_count <= 1:
        return font_size + 5
    room = STORY_H - 10 - 12 - font_size
    return room / (line_count - 1)


def _mc_height(stem_lines, size):
    leading = size + 3
    height = 8 + size + (stem_lines - 1) * leading
    height += 6
    height += size + 3 * leading
    height += 8
    return height


def _order_height(stem_lines, size):
    leading = size + 3
    height = 8 + size + (stem_lines - 1) * leading
    height += 8
    height += 4 * ORDER_ROW
    height += 4
    return height


def draw_header(c, title, grade):
    y = PAGE_H - 34
    c.setFillColorRGB(0, 0, 0)
    c.setFont("Helvetica-Bold", 16)
    c.drawString(LEFT, y, title)
    c.setFont("Helvetica", 11)
    grade_width = pdfmetrics.stringWidth(grade, "Helvetica", 11)
    c.drawString(PAGE_W - RIGHT - grade_width, y + 1, grade)
    y -= 26
    c.setFont("Helvetica", 13)
    c.drawString(LEFT, y, "Name:")
    name_line = LEFT + pdfmetrics.stringWidth("Name: ", "Helvetica", 13)
    c.setStrokeColorRGB(0, 0, 0)
    c.setLineWidth(0.8)
    c.line(name_line, y - 2, name_line + 210, y - 2)
    date_x = name_line + 230
    c.drawString(date_x, y, "Date:")
    date_line = date_x + pdfmetrics.stringWidth("Date: ", "Helvetica", 13)
    c.line(date_line, y - 2, PAGE_W - RIGHT, y - 2)


def draw_footer(c, number, total):
    c.setFillColorRGB(0, 0, 0)
    c.setFont("Helvetica", 11)
    c.drawCentredString(PAGE_W / 2, 20, f"Passage {number} of {total}")


def draw_story(c, text, font_size, leading):
    width = content_width()
    c.setStrokeColorRGB(0, 0, 0)
    c.setLineWidth(1.25)
    c.rect(LEFT, STORY_BOTTOM, width, STORY_H, stroke=1, fill=0)
    lines = passage_lines(text, font_size, width - 16)
    c.setFillColorRGB(0, 0, 0)
    c.setFont("Helvetica", font_size)
    y = STORY_TOP - 10 - font_size
    for line in lines:
        if line:
            c.drawString(LEFT + 8, y, line)
        y -= leading


def draw_direction(c):
    c.setFillColorRGB(0, 0, 0)
    c.setFont("Helvetica-Oblique", 11)
    c.drawString(
        LEFT,
        STORY_BOTTOM - 16,
        "Choose the best answer. Then number the events from 1 to 4.",
    )


def draw_questions(c, passage, question_size):
    width = content_width()
    text_width = width - 16
    top = QUESTION_TOP
    for index, question in enumerate(passage["questions"], start=1):
        _draw_choices(
            c, LEFT, top, width, MC_H, index, question, text_width, question_size
        )
        top -= MC_H + QUESTION_GAP
    _draw_order(
        c, LEFT, top, width, ORDER_H, passage["printed"], text_width, question_size
    )


def _draw_choices(c, x, top, width, height, number, question, text_width, size):
    c.setStrokeColorRGB(0, 0, 0)
    c.setLineWidth(1.1)
    c.rect(x, top - height, width, height, stroke=1, fill=0)
    stem_leading = size + 3
    choice_leading = size + 3
    stem_lines = wrap_text(
        f"{number}. {question['stem']}",
        "Helvetica-Bold",
        size,
        text_width - 8,
    )
    block = _mc_height(len(stem_lines), size)
    y = top - max(8, (height - block) / 2) - size
    c.setFillColorRGB(0, 0, 0)
    c.setFont("Helvetica-Bold", size)
    for line in stem_lines:
        c.drawString(x + 8, y, line)
        y -= stem_leading
    y -= 6 - (stem_leading - size)
    number_width = pdfmetrics.stringWidth("A. ", "Helvetica-Bold", size)
    for letter, choice in zip(LETTERS, question["choices"]):
        circle_x = x + 22
        circle_y = y + size * 0.32
        c.setLineWidth(1.2)
        c.circle(circle_x, circle_y, 5.4, stroke=1, fill=0)
        c.setFont("Helvetica-Bold", size)
        c.drawString(x + 34, y, f"{letter}.")
        c.setFont("Helvetica", size)
        c.drawString(x + 38 + number_width, y, choice)
        y -= choice_leading


def _draw_order(c, x, top, width, height, events, text_width, size):
    c.setStrokeColorRGB(0, 0, 0)
    c.setLineWidth(1.1)
    c.rect(x, top - height, width, height, stroke=1, fill=0)
    stem_leading = size + 3
    stem = "3. Number these in the order they happened in the story."
    stem_lines = wrap_text(stem, "Helvetica-Bold", size, text_width - 8)
    block = _order_height(len(stem_lines), size)
    y = top - max(8, (height - block) / 2) - size
    c.setFillColorRGB(0, 0, 0)
    c.setFont("Helvetica-Bold", size)
    for line in stem_lines:
        c.drawString(x + 8, y, line)
        y -= stem_leading
    y -= 8 - (stem_leading - size)
    for event in events:
        blank_x = x + 16
        c.setStrokeColorRGB(0, 0, 0)
        c.setLineWidth(0.9)
        c.line(blank_x, y - 2, blank_x + ORDER_BLANK, y - 2)
        c.setFillColorRGB(0, 0, 0)
        c.setFont("Helvetica", size)
        c.drawString(blank_x + ORDER_BLANK + 8, y, event["text"])
        y -= ORDER_ROW


def write_student_packet(path, passages, spec):
    font_size = spec["font_size"]
    width = content_width()
    text_width = width - 16
    longest = max(
        len(passage_lines(passage["text"], font_size, text_width))
        for passage in passages
    )
    leading = min(font_size + 6, _leading_for(font_size, longest))
    c = canvas.Canvas(str(path), pagesize=letter)
    c.setTitle(f"{spec['label']} Character, Setting, and Order")
    for index, passage in enumerate(passages, start=1):
        if index > 1:
            c.showPage()
        draw_header(c, passage["title"], spec["label"])
        draw_story(c, passage["text"], font_size, leading)
        draw_direction(c)
        draw_questions(c, passage, spec["question_size"])
        draw_footer(c, index, len(passages))
    c.save()
    return leading


def key_entries(passages, width):
    entries = []
    order_stem = "Number these in the order they happened in the story."
    for number, passage in enumerate(passages, start=1):
        raw = [(True, f"{number}. {passage['title']}")]
        for index, question in enumerate(passage["questions"], start=1):
            letter = question["answer"]
            choice = question["choices"][LETTERS.index(letter)]
            raw.append((False, f"{index}. {question['stem']}"))
            raw.append((False, f"     {letter}. {choice}"))
        numbers = ", ".join(str(item["number"]) for item in passage["printed"])
        raw.append((False, f"3. {order_stem}"))
        raw.append((False, f"     {numbers}"))
        for item in passage["printed"]:
            raw.append((False, f"     {item['number']}. {item['text']}"))
        lines = []
        for bold, text in raw:
            font = "Helvetica-Bold" if bold else "Helvetica"
            wrapped = wrap_text(text, font, 11, width)
            for line_index, line in enumerate(wrapped):
                lines.append((bold and line_index == 0, line))
        entries.append(lines)
    return entries


def pack_key_pages(entries):
    leading = 14
    usable = PAGE_H - 108 - 36
    pages = []
    current = []
    used = 0
    for lines in entries:
        height = len(lines) * leading + 10
        if current and used + height > usable:
            pages.append(current)
            current = []
            used = 0
        current.append(lines)
        used += height
    if current:
        pages.append(current)
    return pages


def write_answer_key(path, passages, spec):
    title = f"{spec['label']} Character, Setting, and Order"
    width = content_width()
    pages = pack_key_pages(key_entries(passages, width))
    total = len(pages)
    c = canvas.Canvas(str(path), pagesize=letter)
    c.setTitle(f"Answer Key: {title}")
    for page_index, entries in enumerate(pages):
        if page_index:
            c.showPage()
        y = PAGE_H - 36
        c.setFillColorRGB(0, 0, 0)
        c.setFont("Helvetica-Bold", 16)
        c.drawString(LEFT, y, "Answer Key")
        y -= 18
        c.setFont("Helvetica", 13)
        c.drawString(LEFT, y, title)
        y -= 10
        c.setStrokeColorRGB(0, 0, 0)
        c.setLineWidth(1)
        c.line(LEFT, y, PAGE_W - RIGHT, y)
        y -= 18
        for lines in entries:
            for bold, line in lines:
                c.setFont("Helvetica-Bold" if bold else "Helvetica", 11)
                c.drawString(LEFT, y, line)
                y -= 14
            y -= 10
        c.setFont("Helvetica", 11)
        c.drawCentredString(PAGE_W / 2, 20, f"Page {page_index + 1} of {total}")
    c.save()
    return total


SPECS = [
    {
        "folder": "grade-1",
        "label": "Grade 1",
        "font_size": 16,
        "question_size": 13,
        "seed": 101,
        "module": "passages_elements.grade1",
    },
    {
        "folder": "grade-2",
        "label": "Grade 2",
        "font_size": 15,
        "question_size": 12,
        "seed": 202,
        "module": "passages_elements.grade2",
    },
    {
        "folder": "grade-3",
        "label": "Grade 3",
        "font_size": 13,
        "question_size": 12,
        "seed": 303,
        "module": "passages_elements.grade3",
    },
    {
        "folder": "grade-4",
        "label": "Grade 4",
        "font_size": 12,
        "question_size": 11,
        "seed": 404,
        "module": "passages_elements.grade4",
    },
    {
        "folder": "grade-5",
        "label": "Grade 5",
        "font_size": 12,
        "question_size": 11,
        "seed": 505,
        "module": "passages_elements.grade5",
    },
]


def load_specs(only):
    import importlib

    specs = []
    for spec in SPECS:
        if only and spec["folder"] not in only and spec["label"].lower() not in only:
            continue
        module = importlib.import_module(spec["module"])
        loaded = dict(spec)
        loaded["passages"] = module.PASSAGES
        specs.append(loaded)
    if not specs:
        names = ", ".join(spec["folder"] for spec in SPECS)
        raise SystemExit(f"No matching grade. Choose from: {names}")
    return specs


def main():
    only = set(sys.argv[1:])
    prepared = []
    for spec in load_specs(only):
        passages = copy.deepcopy(spec["passages"])
        place_answers(passages, spec["seed"])
        place_events(passages, spec["seed"] + 1)
        prepared.append((spec, passages))
    errors = []
    for spec, passages in prepared:
        errors.extend(validate(passages, spec))
    if errors:
        raise SystemExit("\n".join(errors))
    for spec, passages in prepared:
        folder = OUT_ROOT / spec["folder"]
        folder.mkdir(parents=True, exist_ok=True)
        student_path = folder / STUDENT_NAME
        key_path = folder / KEY_NAME
        leading = write_student_packet(student_path, passages, spec)
        key_pages = write_answer_key(key_path, passages, spec)
        target = story_line_target(spec["font_size"])
        print(
            f"Wrote {student_path} ({PASSAGE_COUNT} pages, "
            f"story leading {leading:.1f}, line target {target})"
        )
        print(f"Wrote {key_path} ({key_pages} pages)")


if __name__ == "__main__":
    main()
