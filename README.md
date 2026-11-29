# Worksheets

A library of printable worksheets for special education. Each sheet is written for a specific skill and a specific level, so a teacher can pull the right page without rewriting it for the student in front of them.

Worksheets will vary in difficulty inside every folder. A folder is a skill or a grade band, not a single level.

## Where things go

### Math — `math/`

Computation and applied math.

| Folder | What belongs here |
| --- | --- |
| `multiplication/` | Facts, arrays, and multi-digit multiplication |
| `addition-subtraction/` | Addition and subtraction, from facts through multi-digit work |
| `word-problems/` | Story problems that use the operations above |
| `rounding/` | Rounding to the nearest 10 and 100 |

### Reading — `reading/`

Phonics and oral reading. These pages target how words are decoded and read, not passage comprehension.

| Folder | What belongs here |
| --- | --- |
| `short-vowels/` | CVC and other short-vowel patterns, including CCVC and CVCC blends |
| `long-vowels/` | Silent-e and other long-vowel patterns |
| `vowel-teams/` | Two-letter vowel spellings (ai, ea, oa, and so on) |
| `fluency/` | Repeated reading, phrase practice, and rate-building pages |

### Reading comprehension — `reading-comp/`

Passages with questions, organized by grade so the text and the questions match the student.

| Folder | What belongs here |
| --- | --- |
| `grade-1/` through `grade-5/` | Passages and questions written at that grade level |

### Writing — `writing/`

Story starters and other pages that ask the student to write.

| Folder | What belongs here |
| --- | --- |
| `prompts/` | Story beginnings with lined space to continue the story |
| `thankful/` | A lined page for writing what the student is thankful for |
| `descriptive-sentences/` | Sentences where the student adds adjectives to marked nouns |

## How we add a worksheet

Drop the finished file in the folder that matches its skill. Name the file so the skill and level are obvious from the filename, for example `multiplication-facts-2s-level-1.pdf`.

## Generating a worksheet

PDFs are generated from a Python script. Edit the script and run it again. Do not edit a PDF by hand, or the student pages and the answer key will drift apart.

Needs Python 3. ReportLab is listed in `requirements.txt`.

```
pip install -r requirements.txt
python scripts/word_problems_2digit.py
python scripts/word_problems_2digit_fall_winter.py
python scripts/word_problems_2digit_multistep.py
python scripts/word_problems_2digit_multistep_fall_winter.py
python scripts/word_problems_onestep.py
python scripts/word_problems_onestep_set2.py
python scripts/word_problems_onestep_fall_winter.py
python scripts/word_problems.py
python scripts/word_problems_set2.py
python scripts/word_problems_fall_winter.py
python scripts/subtraction_3digit.py
python scripts/addition_subtraction_2digit.py
python scripts/addition_subtraction_1digit.py
python scripts/multiplication_2digit.py
python scripts/multiplication_2x1.py
python scripts/rounding.py
python scripts/reading_comp.py
python scripts/reading_comp_mc.py
python scripts/reading_comp_elements.py
python scripts/writing_prompts.py
python scripts/writing_prompts.py fall
python scripts/writing_prompts.py halloween
python scripts/writing_prompts.py thanksgiving
python scripts/writing_prompts.py winter
python scripts/descriptive_sentences.py
python scripts/thankful_writing.py
python scripts/cvc_short_vowels.py
python scripts/ccvc_cvcc.py
python scripts/long_vowels.py
python scripts/vowel_teams.py
```

### Single-step addition and subtraction (2-digit)

| | |
| --- | --- |
| Script | `scripts/word_problems_2digit.py` |
| Student packet | `math/word-problems/addition-subtraction-2-digit.pdf` |
| Answer key | `math/word-problems/addition-subtraction-2-digit-answer-key.pdf` |

The student packet is US Letter, 20 pages, 5 problems per page (100 problems). Addition and subtraction are mixed. Each story is one step only. Every number in the story, and the answer, is two digits (10–99).

- Stories are Helvetica at 14 pt, with an answer line under each problem
- Problems are numbered 1–100 and continue from page to page
- Each student page has a name line, a date line, and a page number such as “Page 3 of 20”
- The answer key is a separate PDF. Each line shows the problem number, the equation, and the final answer

Problems live in `RAW_PROBLEMS` in the script. Each one is a one-step story:

- `a` and `b` are whole numbers from 10 to 99. They are the only numbers in the story
- `op` is `+` or `-`
- The answer must also be from 10 to 99
- `unit` is the word on the answer, such as `crayons`, so the key reads `84 crayons`
- `template` is the story. Write `{a}` and `{b}` where the numbers go. Do not type the digits into the sentence

```python
{
    "a": 48,
    "op": "+",
    "b": 36,
    "unit": "crayons",
    "template": (
        "Maya has {a} crayons. She buys {b} more. How many crayons "
        "does Maya have now?"
    ),
}
```

The script does the arithmetic. It stops without writing the PDFs if a problem breaks a rule:

- The list is not exactly 100 problems
- A number or the final answer is outside 10–99
- The story text does not contain `a` and `b`
- A story is too long to fit above its answer line

Keep a story to two short sentences so it fits.

A fall-and-winter companion uses the same 20 pages, 100 problems, and two-digit rules. Stories are about the harvest and about snow. The header says "Fall and Winter Word Problems."

| | |
| --- | --- |
| Script | `scripts/word_problems_2digit_fall_winter.py` |
| Student packet | `math/word-problems/addition-subtraction-2-digit-fall-winter.pdf` |
| Answer key | `math/word-problems/addition-subtraction-2-digit-fall-winter-answer-key.pdf` |

The companion reuses the layout in `scripts/word_problems_2digit.py`. Stories live in `FALL_ADD`, `FALL_SUB`, `WINTER_ADD`, and `WINTER_SUB`. There are 49 additions and 51 subtractions.

### Single-step addition and subtraction (2-digit), set 2

| | |
| --- | --- |
| Script | `scripts/word_problems_2digit_set2.py` |
| Student packet | `math/word-problems/addition-subtraction-2-digit-2.pdf` |
| Answer key | `math/word-problems/addition-subtraction-2-digit-2-answer-key.pdf` |

The second set reuses the layout and story templates from the 2-digit worksheet. It builds 100 one-step problems with deterministic, two-digit numbers that are not combinations used in set 1 or the fall-and-winter companion.

### Single-step addition and subtraction (3-digit)

| | |
| --- | --- |
| Script | `scripts/word_problems_onestep.py` |
| Student packet | `math/word-problems/addition-subtraction-3-digit.pdf` |
| Answer key | `math/word-problems/addition-subtraction-3-digit-answer-key.pdf` |

The student packet is US Letter, 20 pages, 5 problems per page (100 problems). Addition and subtraction are mixed. Each story is one step only.

- Stories are Helvetica at 14 pt, with an answer line under each problem
- Problems are numbered 1–100 and continue from page to page
- Each student page has a name line, a date line, and a page number such as “Page 3 of 20”
- The answer key is a separate PDF. Each line shows the problem number, the equation, and the final answer

Problems live in `RAW_PROBLEMS` in the script. Each one is a one-step story:

- `a` and `b` are whole numbers from 0 to 999. They are the only numbers in the story
- `op` is `+` or `-`
- `unit` is the word on the answer, such as `crayons`, so the key reads `384 crayons`
- `template` is the story. Write `{a}` and `{b}` where the numbers go. Do not type the digits into the sentence

```python
{
    "a": 248,
    "op": "+",
    "b": 136,
    "unit": "crayons",
    "template": (
        "Maya has {a} crayons. She buys {b} more. How many crayons "
        "does Maya have now?"
    ),
}
```

The script does the arithmetic. It stops without writing the PDFs if a problem breaks a rule:

- The list is not exactly 100 problems
- A number or the final answer is outside 0–999
- The story text does not contain `a` and `b`
- A story is too long to fit above its answer line

Keep a story to two short sentences so it fits.

A second set uses the same layout and rules with new numbers (not repeated from set 1). The student packet is 40 pages and 200 problems.

| | |
| --- | --- |
| Script | `scripts/word_problems_onestep_set2.py` |
| Student packet | `math/word-problems/addition-subtraction-3-digit-2.pdf` |
| Answer key | `math/word-problems/addition-subtraction-3-digit-2-answer-key.pdf` |

The script imports layout helpers from `scripts/word_problems_onestep.py`. It builds 200 stories from the same templates as set 1 and the fall-and-winter companion, with a fixed random seed so runs stay reproducible.

A fall-and-winter companion uses the same 20 pages, 100 problems, and three-digit rules. The header says "Fall and Winter Word Problems."

| | |
| --- | --- |
| Script | `scripts/word_problems_onestep_fall_winter.py` |
| Student packet | `math/word-problems/addition-subtraction-3-digit-fall-winter.pdf` |
| Answer key | `math/word-problems/addition-subtraction-3-digit-fall-winter-answer-key.pdf` |

The companion reuses the layout in `scripts/word_problems_onestep.py`. Stories live in `FALL_ADD`, `FALL_SUB`, `WINTER_ADD`, and `WINTER_SUB`. There are 49 additions and 51 subtractions.

### Multi-step addition and subtraction (2-digit)

| | |
| --- | --- |
| Script | `scripts/word_problems_2digit_multistep.py` |
| Student packet | `math/word-problems/addition-subtraction-2-digit-multistep.pdf` |
| Answer key | `math/word-problems/addition-subtraction-2-digit-multistep-answer-key.pdf` |

The student packet is US Letter, 10 pages, 5 problems per page (50 problems). Each story is two steps. Every number in the story, both middle steps, and the answer is two digits (10–99).

- Stories are Helvetica at 14 pt, with an answer line under each problem
- Problems are numbered 1–50 and continue from page to page
- Each student page has a name line, a date line, and a page number such as “Page 3 of 10”
- The answer key is a separate PDF. Each line shows the problem number, both steps, and the final answer

Problems live in `RAW_PROBLEMS` in the script. Each one is a two-step story:

- `a`, `b`, and `c` are whole numbers from 10 to 99. They are the only numbers in the story
- `op1` and `op2` are `+` or `-`, in the order the story happens
- The middle step and final answer must also be from 10 to 99
- `unit` is the word on the answer, such as `crayons`, so the key reads `39 crayons`
- `template` is the story. Write `{a}`, `{b}`, and `{c}` where the numbers go. Do not type the digits into the sentence

```python
{
    "a": 48,
    "op1": "+",
    "b": 26,
    "op2": "-",
    "c": 35,
    "unit": "crayons",
    "template": (
        "Maya has {a} crayons. She buys {b} more. Then she gives {c} "
        "crayons to her class. How many crayons does Maya have left?"
    ),
}
```

The script does the arithmetic. It stops without writing the PDFs if a problem breaks a rule:

- The list is not exactly 50 problems
- A number, a middle step, or the final answer is outside 10–99
- The story text does not contain `a`, `b`, and `c`
- A story is too long to fit above its answer line

Keep a story to two or three short sentences so it fits.

A fall-and-winter companion uses the same 10 pages, 50 problems, and two-digit rules. The header says "Fall and Winter Word Problems."

| | |
| --- | --- |
| Script | `scripts/word_problems_2digit_multistep_fall_winter.py` |
| Student packet | `math/word-problems/addition-subtraction-2-digit-multistep-fall-winter.pdf` |
| Answer key | `math/word-problems/addition-subtraction-2-digit-multistep-fall-winter-answer-key.pdf` |

The companion reuses the layout in `scripts/word_problems_2digit_multistep.py`. Stories live in `PLUS_PLUS`, `PLUS_MINUS`, `MINUS_PLUS`, and `MINUS_MINUS`. The mix is 15 additions of two steps, 10 addition-then-subtraction, 12 subtraction-then-addition, and 13 subtractions of two steps.

### Multi-step addition and subtraction (3-digit)

| | |
| --- | --- |
| Script | `scripts/word_problems.py` |
| Student packet | `math/word-problems/addition-subtraction-3-digit-multistep.pdf` |
| Answer key | `math/word-problems/addition-subtraction-3-digit-multistep-answer-key.pdf` |

The student packet is US Letter, 10 pages, 5 problems per page (50 problems).

- Stories are Helvetica at 14 pt, with an answer line under each problem
- Problems are numbered 1–50 and continue from page to page
- Each student page has a name line, a date line, and a page number such as “Page 3 of 10”
- The answer key is a separate PDF. Each line shows the problem number, both steps, and the final answer

Problems live in `RAW_PROBLEMS` in the script. Each one is a two-step story:

- `a`, `b`, and `c` are whole numbers from 0 to 999. They are the only numbers in the story
- `op1` and `op2` are `+` or `-`, in the order the story happens
- `unit` is the word on the answer, such as `crayons`, so the key reads `209 crayons`
- `template` is the story. Write `{a}`, `{b}`, and `{c}` where the numbers go. Do not type the digits into the sentence

```python
{
    "a": 248,
    "op1": "+",
    "b": 36,
    "op2": "-",
    "c": 75,
    "unit": "crayons",
    "template": (
        "Maya has {a} crayons. She buys {b} more. Then she gives {c} "
        "crayons to her class. How many crayons does Maya have left?"
    ),
}
```

The script does the arithmetic. It stops without writing the PDFs if a problem breaks a rule:

- The list is not exactly 50 problems
- A number, a middle step, or the final answer is outside 0–999
- The story text does not contain `a`, `b`, and `c`
- A story is too long to fit above its answer line

Keep a story to two or three short sentences so it fits.

A second set uses the same layout and rules with new numbers (not repeated from set 1). The student packet is 20 pages and 100 problems.

| | |
| --- | --- |
| Script | `scripts/word_problems_set2.py` |
| Student packet | `math/word-problems/addition-subtraction-3-digit-multistep-2.pdf` |
| Answer key | `math/word-problems/addition-subtraction-3-digit-multistep-2-answer-key.pdf` |

The script imports layout helpers from `scripts/word_problems.py`. It builds 100 stories from the same templates as set 1 and the fall-and-winter companion, with a fixed random seed so runs stay reproducible.

A fall-and-winter companion uses the same 10 pages, 50 problems, and three-digit rules. The header says "Fall and Winter Word Problems."

| | |
| --- | --- |
| Script | `scripts/word_problems_fall_winter.py` |
| Student packet | `math/word-problems/addition-subtraction-3-digit-multistep-fall-winter.pdf` |
| Answer key | `math/word-problems/addition-subtraction-3-digit-multistep-fall-winter-answer-key.pdf` |

The companion reuses the layout in `scripts/word_problems.py`. Stories live in `PLUS_PLUS`, `PLUS_MINUS`, `MINUS_PLUS`, and `MINUS_MINUS`. The mix is 15 additions of two steps, 10 addition-then-subtraction, 12 subtraction-then-addition, and 13 subtractions of two steps.

### 3-digit subtraction

`python scripts/subtraction_3digit.py` writes a 50-page packet and a compact answer key.

| | |
| --- | --- |
| Script | `scripts/subtraction_3digit.py` |
| Student packet | `math/addition-subtraction/subtraction-3-digit.pdf` |
| Answer key | `math/addition-subtraction/subtraction-3-digit-answer-key.pdf` |

Each page is a 5 by 5 grid of vertical 3-digit problems. Problems that need regrouping are mixed with problems that do not. Both numbers are 3 digits, and the answer is never negative. Problems are numbered 1–25 on every page, and the pages are numbered, such as “Page 3 of 50.”

### 2-digit addition and subtraction

`python scripts/addition_subtraction_2digit.py` writes a 50-page packet and a compact answer key.

| | |
| --- | --- |
| Script | `scripts/addition_subtraction_2digit.py` |
| Student packet | `math/addition-subtraction/addition-subtraction-2-digit.pdf` |
| Answer key | `math/addition-subtraction/addition-subtraction-2-digit-answer-key.pdf` |

Each page is a 5 by 5 grid of vertical 2-digit problems. Addition and subtraction are mixed. Both numbers and the answer are from 10 to 99. Problems are numbered 1–25 on every page, and the pages are numbered, such as “Page 3 of 50.”

### 2-digit addition and subtraction, set 2

| | |
| --- | --- |
| Script | `scripts/addition_subtraction_2digit_set2.py` |
| Student packet | `math/addition-subtraction/addition-subtraction-2-digit-2.pdf` |
| Answer key | `math/addition-subtraction/addition-subtraction-2-digit-2-answer-key.pdf` |

The second set reuses the 50-page grid layout and deterministic generation pattern. It has 1,250 new equation combinations that do not appear in set 1.

### Single-digit addition and subtraction

`python scripts/addition_subtraction_1digit.py` writes a 50-page packet and a compact answer key.

| | |
| --- | --- |
| Script | `scripts/addition_subtraction_1digit.py` |
| Student packet | `math/addition-subtraction/addition-subtraction-1-digit.pdf` |
| Answer key | `math/addition-subtraction/addition-subtraction-1-digit-answer-key.pdf` |

Each page has addition on the top half and subtraction on the bottom half. Each half is a 5 by 3 grid of vertical problems (15 addition, 15 subtraction). Both numbers are single digits (0–9). Addition answers may be one or two digits. Subtraction answers are never negative. Problems are numbered 1–30 on every page, and the pages are numbered, such as “Page 3 of 50.”

### 2-digit multiplication

`python scripts/multiplication_2digit.py` writes a 50-page packet and a compact answer key.

| | |
| --- | --- |
| Script | `scripts/multiplication_2digit.py` |
| Student packet | `math/multiplication/multiplication-2-digit.pdf` |
| Answer key | `math/multiplication/multiplication-2-digit-answer-key.pdf` |

Each page is a 5 by 5 grid of vertical 2-digit by 2-digit problems. Both factors are from 10 to 99. Problems are numbered 1–25 on every page, and the pages are numbered, such as “Page 3 of 50.”

### 2-digit by 1-digit multiplication

`python scripts/multiplication_2x1.py` writes a 50-page packet and a compact answer key.

| | |
| --- | --- |
| Script | `scripts/multiplication_2x1.py` |
| Student packet | `math/multiplication/multiplication-2x1.pdf` |
| Answer key | `math/multiplication/multiplication-2x1-answer-key.pdf` |

Each page is a 5 by 5 grid of vertical 2-digit by 1-digit problems. The first factor is from 10 to 99, and the second is from 1 to 9. Problems are numbered 1–25 on every page, and the pages are numbered, such as “Page 3 of 50.”

### Rounding

`python scripts/rounding.py` writes a 50-page packet and a compact answer key.

| | |
| --- | --- |
| Script | `scripts/rounding.py` |
| Student packet | `math/rounding/rounding-10-and-100.pdf` |
| Answer key | `math/rounding/rounding-10-and-100-answer-key.pdf` |

Each page has four labeled groups. The instruction is printed once, on the group.

- Nearest 10: 24 numbers in four columns. The student writes the rounded number.
- Nearest 100: 24 numbers in four columns.
- Both sides, nearest 10: 9 numbers in three columns. The student writes the tens on each side and circles the correct one.
- Both sides, nearest 100: 9 numbers in three columns.

A number that ends in 5, or 50, rounds up.

### Making the next set

1. Copy `scripts/word_problems.py` and give the copy a name that matches the skill.
2. Replace `RAW_PROBLEMS` and the two output filenames. Put the PDFs in the folder for that skill. Name the student file so the skill and level are obvious, and add `-answer-key` to the teacher file.
3. Keep this layout unless the skill needs a different one: letter size, 14 pt, name and date, numbered problems, numbered pages, an answer line, and a separate key.
4. Run the new script.

### CVC short vowels

| | |
| --- | --- |
| Script | `scripts/cvc_short_vowels.py` |
| Student packet | `reading/short-vowels/cvc-mixed.pdf` |
| Answer key | `reading/short-vowels/cvc-mixed-answer-key.pdf` |

`python scripts/cvc_short_vowels.py` writes a mixed short-vowel CVC packet: 30 worksheets, 2 pages each (60 student pages), plus a compact answer key.

Each worksheet mixes short a, e, i, o, and u. Pictures are PNG clipart in `reading/short-vowels/images/` (one file per word, e.g. `cat.png`). Most icons are [Twemoji](https://github.com/twitter/twemoji) assets. Sections on each worksheet:

- Spell the Word: 6 pictures (2×3) with three letter boxes under each
- Unscramble: 8 pictures (2×4) with scrambled letters and a write-on line
- Choose the Word: 5 minimal-pair sentences; circle the word that fits
- Code Breakers: one symbol-to-letter key and 10 coded words in two columns, with letter boxes
- Rhyme Match: 5 pairs in two shuffled columns; draw lines to match

Page 1 holds Spell and Unscramble. Page 2 holds Choose the Word, Code Breakers, and Rhyme Match. Each page has a name line, a date line, and a page number such as “Page 3 of 60.”

### CCVC and CVCC blends

| | |
| --- | --- |
| Script | `scripts/ccvc_cvcc.py` |
| Student packet | `reading/short-vowels/ccvc-cvcc-mixed.pdf` |
| Answer key | `reading/short-vowels/ccvc-cvcc-mixed-answer-key.pdf` |
| Images | `reading/short-vowels/images/` |

`python scripts/ccvc_cvcc.py` writes 30 worksheets, 2 pages each (60 student pages), plus a compact answer key. Each worksheet mixes CCVC words (frog, stop) and CVCC words (milk, nest). The sections and page layout match the CVC packet, with four letter boxes.

### Long vowels

| | |
| --- | --- |
| Script | `scripts/long_vowels.py` |
| Student packet | `reading/long-vowels/long-vowels-mixed.pdf` |
| Answer key | `reading/long-vowels/long-vowels-mixed-answer-key.pdf` |
| Images | `reading/long-vowels/images/` |

`python scripts/long_vowels.py` writes 30 worksheets, 2 pages each (60 student pages), plus a compact answer key. Each worksheet mixes silent-e long a, i, o, and u (cake, bike, rose, flute). The sections and page layout match the CVC packet. Letter boxes match the word.

### Vowel teams

| | |
| --- | --- |
| Script | `scripts/vowel_teams.py` |
| Student packet | `reading/vowel-teams/vowel-teams-mixed.pdf` |
| Answer key | `reading/vowel-teams/vowel-teams-mixed-answer-key.pdf` |
| Images | `reading/vowel-teams/images/` |

`python scripts/vowel_teams.py` writes 30 worksheets, 2 pages each (60 student pages), plus a compact answer key. Each worksheet mixes vowel teams such as ai, ay, ea, ee, ie, oa, ow, oo, ue, and ui (rain, tree, boat, moon). The sections and page layout match the CVC packet. Letter boxes match the word.

### Reading comprehension

`python scripts/reading_comp.py` writes a 20-page student packet and a compact answer key for each of grades 1, 2, and 3.

| Grade | Student packet | Answer key |
| --- | --- | --- |
| 1 | `reading-comp/grade-1/decodable-passages.pdf` | `reading-comp/grade-1/decodable-passages-answer-key.pdf` |
| 2 | `reading-comp/grade-2/passages.pdf` | `reading-comp/grade-2/passages-answer-key.pdf` |
| 3 | `reading-comp/grade-3/instructional-passages.pdf` | `reading-comp/grade-3/instructional-passages-answer-key.pdf` |

Each student page is one story. The boxes fill the page from top to bottom:

- A full-width box with the passage
- Setting and Character, side by side
- Beginning (State Problem)
- Middle (Three Events), with lines numbered 1, 2, and 3
- Ending (Solution)

The header has the story title, the grade, and a name and date line. The footer says which passage it is, such as “Passage 4 of 20.” Passage type is 16 pt in grade 1, 14 pt in grade 2, and 12 pt in grade 3. Labels are 14 pt. The answer boxes are blank writing space.

The answer key is separate. Each entry lists the passage number and title, then the setting, character, beginning, three events, and ending.

Passages live in `GRADE_1`, `GRADE_2`, and `GRADE_3` in `scripts/reading_comp.py`. Each one needs a title, the passage, and the story-map answers. The script stops if a grade does not have 20 passages, if a word count is outside its band, or if a grade 1 word is not decodable.

- Grade 1 is about 60–90 words. Words use short vowels, blends, digraphs (`sh`, `ch`, `th`, `ck`), and silent-e. No vowel teams. Heart words are only `the`, `a`, `to`, `said`, `was`, `of`, `you`, `have`, `they`, `she`, `he`, `are`, `for`, `her`, and `what`.
- Grade 2 is about 100–140 words, in two or three short paragraphs.
- Grade 3 is about 150–190 words, in three or four paragraphs, still short enough to leave room to write.

### Intermediate multiple choice

`python scripts/reading_comp_mc.py` writes a 30-page student packet and a compact answer key for each of grades 1 through 5. Pass an optional folder name, such as `grade-3`, to rebuild one grade.

| Grade | Student packet | Answer key |
| --- | --- | --- |
| 1 | `reading-comp/grade-1/intermediate-passages.pdf` | `reading-comp/grade-1/intermediate-passages-answer-key.pdf` |
| 2 | `reading-comp/grade-2/intermediate-passages.pdf` | `reading-comp/grade-2/intermediate-passages-answer-key.pdf` |
| 3 | `reading-comp/grade-3/intermediate-passages.pdf` | `reading-comp/grade-3/intermediate-passages-answer-key.pdf` |
| 4 | `reading-comp/grade-4/intermediate-passages.pdf` | `reading-comp/grade-4/intermediate-passages-answer-key.pdf` |
| 5 | `reading-comp/grade-5/intermediate-passages.pdf` | `reading-comp/grade-5/intermediate-passages-answer-key.pdf` |

Each page is one story at an intermediate level for that grade. The story fills the top half of the page. It has a problem, three events, and a solution. The bottom half has three multiple-choice questions, each with four answers. The student fills in a circle.

Type size steps down by grade: 16 pt in grade 1, 15 pt in grade 2, 13 pt in grade 3, and 12 pt in grades 4 and 5. The header has the title, the grade, a name line, and a date line. The footer says which passage it is, such as "Passage 4 of 30."

The answer key lists the passage number, the title, each question, and the correct choice.

Passages live in `scripts/passages_mc/`. Each one needs a title, the main character's name, the story, and three questions. A question stores the correct choice and three wrong choices. The script assigns the letters A through D so they stay spread out. It stops if a grade does not have 30 passages, if a story does not fill about half a page, or if a question does not fit in its box.

### Character, setting, and order

`python scripts/reading_comp_elements.py` writes a 30-page student packet and a compact answer key for each of grades 1 through 5. Pass an optional folder name, such as `grade-5`, to rebuild one grade.

| Grade | Student packet | Answer key |
| --- | --- | --- |
| 1 | `reading-comp/grade-1/character-setting-order.pdf` | `reading-comp/grade-1/character-setting-order-answer-key.pdf` |
| 2 | `reading-comp/grade-2/character-setting-order.pdf` | `reading-comp/grade-2/character-setting-order-answer-key.pdf` |
| 3 | `reading-comp/grade-3/character-setting-order.pdf` | `reading-comp/grade-3/character-setting-order-answer-key.pdf` |
| 4 | `reading-comp/grade-4/character-setting-order.pdf` | `reading-comp/grade-4/character-setting-order-answer-key.pdf` |
| 5 | `reading-comp/grade-5/character-setting-order.pdf` | `reading-comp/grade-5/character-setting-order-answer-key.pdf` |

Each page is one story at an intermediate level for that grade. The story fills the top half of the page. The bottom half has three questions. The student marks who the main character is and what the setting is. Each of those has four choices. Then the student numbers four events from 1 to 4 in the order they happened. The events are printed out of order, each with an underlined blank.

Type size steps down by grade: 16 pt in grade 1, 15 pt in grade 2, 13 pt in grade 3, and 12 pt in grades 4 and 5. The header has the title, the grade, a name line, and a date line. The footer says which passage it is, such as "Passage 4 of 30."

The answer key lists the passage number, the title, the character choice, the setting choice, and the four events with the numbers in the order they are printed on the page.

Stories live in `scripts/passages_elements/`. Each one needs a title, the main character, the setting, three other character choices, three other settings, the story, and four events in story order. At least two of the other characters are named in the story. The script shuffles the choices and the events. It stops if a grade does not have 30 stories, if a story does not fill about half a page, or if a question does not fit in its box.

### Seasonal story starters

| | |
| --- | --- |
| Script | `scripts/writing_prompts.py` |
| Fall packet | `writing/prompts/fall-story-starters.pdf` |
| Halloween packet | `writing/prompts/halloween-story-starters.pdf` |
| Thanksgiving packet | `writing/prompts/thanksgiving-story-starters.pdf` |
| Winter packet | `writing/prompts/winter-story-starters.pdf` |
| Images | `writing/prompts/images/` |

Each student packet is US Letter, 5 pages. Each page is one story starter for that season.

- The top has a title, a matching illustration, and a short story beginning
- The rest of the page is blank writing lines for the student to continue the story
- Each page has a name line, a date line, and a page number such as “Page 3 of 5”

Prompts live in `PACKETS` in the script. Run with no arguments to rebuild every theme, or pass `fall`, `halloween`, `thanksgiving`, or `winter`. Each prompt needs a title, an image filename in `writing/prompts/images/`, and a starter paragraph.

### Thankful writing page

| | |
| --- | --- |
| Script | `scripts/thankful_writing.py` |
| Student page | `writing/thankful/i-am-thankful-for.pdf` |

One US Letter page. The heading says "I am thankful for..." with autumn leaves beside it. The rest of the page is blank writing lines. The page has a name line and a date line.

### Descriptive adjectives

| | |
| --- | --- |
| Script | `scripts/descriptive_sentences.py` |
| Student packet | `writing/descriptive-sentences/add-adjectives-fall-grade-2.pdf` |
| Answer key | `writing/descriptive-sentences/add-adjectives-fall-grade-2-answer-key.pdf` |

The student packet is US Letter, 10 pages, 5 sentences per page (50 sentences). Sentences are written for grade 2 and use a fall theme.

- Directions are printed once at the top of each page
- Each item shows a short fall sentence with nouns highlighted in yellow and underlined
- The student adds a descriptive adjective before every highlighted noun and writes the new sentence on two lines below
- Each page has a name line, a date line, a grade and theme label, and a page number such as “Page 3 of 10”
- The answer key lists four suggested adjectives for each highlighted noun. Other fitting adjectives are also correct

Items live in `RAW_ITEMS` in the script. Each one needs a braced template, such as `The {leaf} fell from the {tree}.`, and four suggestions per noun. The script stops if the list is not exactly 50 items, if suggestions do not match the nouns, or if a sentence wraps too far.
