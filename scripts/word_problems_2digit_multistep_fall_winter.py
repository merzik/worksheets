#!/usr/bin/env python3
"""Build fall-and-winter multi-step 2-digit word-problem PDFs.

Writes a 10-page student packet (5 problems per page) and a separate
answer key into math/word-problems/. Each story is two steps. Every
number in the story, both middle steps, and the answer is two digits.
"""

from word_problems_2digit_multistep import (
    OUT_DIR,
    STUDENT_PAGES,
    build_problems,
    write_answer_key,
    write_student_packet,
)

TITLE = "Fall and Winter Word Problems"
STUDENT_PDF = OUT_DIR / "addition-subtraction-2-digit-multistep-fall-winter.pdf"
ANSWER_KEY_PDF = OUT_DIR / "addition-subtraction-2-digit-multistep-fall-winter-answer-key.pdf"


def step(a, op1, b, op2, c, unit, template):
    return {
        "a": a,
        "op1": op1,
        "b": b,
        "op2": op2,
        "c": c,
        "unit": unit,
        "template": template,
    }


# 15 sums of two additions. Each step stays inside 10-99.
PLUS_PLUS = [
    step(18, "+", 16, "+", 15, "apples", "The basket had {a} apples. Nora added {b} apples. Then she added {c} more apples. How many apples are in the basket now?"),
    step(22, "+", 13, "+", 21, "mittens", "Hana had {a} mittens. She found {b} more mittens. Then a friend gave her {c} mittens. How many mittens does Hana have now?"),
    step(14, "+", 27, "+", 18, "leaves", "Ava raked {a} leaves into a pile. She raked {b} more leaves. Then Leo raked {c} leaves into the same pile. How many leaves are in the pile?"),
    step(31, "+", 12, "+", 24, "cups of cocoa", "The cafe poured {a} cups of cocoa. It poured {b} more cups at lunch. Then it poured {c} more cups after school. How many cups of cocoa did the cafe pour?"),
    step(17, "+", 25, "+", 19, "acorns", "A squirrel hid {a} acorns. It hid {b} more acorns. Then it hid {c} more acorns. How many acorns did the squirrel hide?"),
    step(23, "+", 14, "+", 28, "sleds", "The hill had {a} sleds. Riders brought {b} more sleds. Then the shop sent {c} more sleds. How many sleds are on the hill now?"),
    step(15, "+", 19, "+", 26, "pumpkin pies", "The bakery made {a} pumpkin pies. It made {b} more pies before the supper. Then it made {c} more pies for the supper. How many pumpkin pies did the bakery make?"),
    step(28, "+", 11, "+", 17, "logs", "Theo stacked {a} logs. He stacked {b} more logs. Then his uncle added {c} logs. How many logs are in the stack now?"),
    step(16, "+", 24, "+", 22, "pinecones", "Owen found {a} pinecones. Nina found {b} pinecones. Then they found {c} more pinecones together. How many pinecones did they find?"),
    step(21, "+", 18, "+", 13, "scarves", "The closet had {a} scarves. Kids hung up {b} more scarves. Then the office added {c} scarves. How many scarves are in the closet now?"),
    step(12, "+", 29, "+", 15, "pears", "Sam picked {a} pears. Eli picked {b} pears. Then Rosa picked {c} pears. How many pears did they pick in all?"),
    step(19, "+", 16, "+", 27, "knit hats", "The booth had {a} knit hats. It got {b} more knit hats. Then a knitter brought {c} more knit hats. How many knit hats does the booth have now?"),
    step(26, "+", 13, "+", 14, "gourds", "The table had {a} gourds. A farmer set out {b} more gourds. Then she set out {c} more gourds. How many gourds are on the table now?"),
    step(11, "+", 22, "+", 18, "snowballs", "Kai rolled {a} snowballs. Amir rolled {b} snowballs. Then they rolled {c} more snowballs together. How many snowballs did they roll?"),
    step(24, "+", 15, "+", 12, "leaf baskets", "The morning class filled {a} leaf baskets. The afternoon class filled {b} leaf baskets. Helpers filled {c} more leaf baskets. How many leaf baskets are filled now?"),
]

# 10 addition-then-subtraction stories.
PLUS_MINUS = [
    step(36, "+", 18, "-", 17, "pumpkins", "The patch had {a} pumpkins. The farmer rolled out {b} more pumpkins. Families took {c} pumpkins home. How many pumpkins are left?"),
    step(28, "+", 25, "-", 16, "cocoa packets", "The kitchen had {a} cocoa packets. Cooks bought {b} more cocoa packets. The weekend trip used {c} cocoa packets. How many cocoa packets are left?"),
    step(42, "+", 19, "-", 24, "cups of cider", "The stand had {a} cups of cider. Workers poured {b} more cups. Visitors drank {c} cups. How many cups of cider are left?"),
    step(15, "+", 47, "-", 28, "blankets", "The shelter had {a} blankets. Neighbors brought {b} more blankets. Workers handed out {c} blankets. How many blankets are left?"),
    step(33, "+", 29, "-", 18, "walnuts", "Jade found {a} walnuts. She found {b} more walnuts. She used {c} walnuts in a snack. How many walnuts does Jade have left?"),
    step(21, "+", 38, "-", 14, "ornaments", "Cora had {a} ornaments. She found {b} more ornaments. She hung {c} ornaments on the tree. How many ornaments does Cora have left?"),
    step(46, "+", 17, "-", 25, "hay bales", "The wagon had {a} hay bales. Farmers loaded {b} more hay bales. The barn took {c} hay bales. How many hay bales are still on the wagon?"),
    step(19, "+", 34, "-", 22, "winter cards", "Luis wrote {a} winter cards. His sister wrote {b} winter cards. They mailed {c} winter cards. How many winter cards do they still have?"),
    step(27, "+", 36, "-", 15, "mums", "Rosa planted {a} mums. She planted {b} more mums. She gave {c} mums to a neighbor. How many mums does Rosa have left?"),
    step(14, "+", 49, "-", 27, "snow shovels", "The school had {a} snow shovels. The town gave {b} more snow shovels. Crews took {c} snow shovels outside. How many snow shovels are left inside?"),
]

# 12 subtraction-then-addition stories.
MINUS_PLUS = [
    step(74, "-", 18, "+", 15, "apples", "The tree had {a} apples. Pickers took {b} apples. A neighbor brought {c} more apples. How many apples are there now?"),
    step(63, "-", 21, "+", 19, "boots", "The mudroom had {a} boots. People put on {b} boots. Guests set down {c} more boots. How many boots are in the mudroom now?"),
    step(85, "-", 29, "+", 17, "cider donuts", "The fair had {a} cider donuts. People bought {b} cider donuts. Bakers brought {c} more cider donuts. How many cider donuts are there now?"),
    step(52, "-", 16, "+", 28, "sleds", "The hut had {a} sleds. Riders took {b} sleds home. The shop sent {c} more sleds. How many sleds does the hut have now?"),
    step(90, "-", 35, "+", 14, "ears of corn", "The crate had {a} ears of corn. Cooks used {b} ears of corn. A farmer added {c} more ears. How many ears of corn are in the crate now?"),
    step(48, "-", 13, "+", 27, "earmuffs", "The booth had {a} earmuffs. It sold {b} earmuffs. A worker brought {c} more earmuffs. How many earmuffs does the booth have now?"),
    step(71, "-", 24, "+", 18, "rakes", "The shed had {a} rakes. Neighbors borrowed {b} rakes. Workers brought back {c} rakes. How many rakes are in the shed now?"),
    step(66, "-", 19, "+", 22, "bells", "The sleigh had {a} bells. Then {b} bells fell off. Riders tied on {c} more bells. How many bells are on the sleigh now?"),
    step(58, "-", 12, "+", 31, "squash", "Ben had {a} squash. He sold {b} squash. Then he picked {c} more squash. How many squash does Ben have now?"),
    step(93, "-", 46, "+", 15, "candy canes", "The jar had {a} candy canes. Noah shared {b} candy canes. A friend added {c} candy canes. How many candy canes are in the jar now?"),
    step(80, "-", 27, "+", 16, "sunflowers", "The field had {a} sunflowers. Visitors cut {b} sunflowers. Gardeners planted {c} more sunflowers. How many sunflowers are in the field now?"),
    step(44, "-", 15, "+", 38, "wreaths", "The shop had {a} wreaths. It sold {b} wreaths. The owner hung {c} more wreaths. How many wreaths does the shop have now?"),
]

# 13 subtraction-then-subtraction stories.
MINUS_MINUS = [
    step(92, "-", 21, "-", 18, "jars of applesauce", "The pantry had {a} jars of applesauce. The class used {b} jars. Then families took {c} jars home. How many jars of applesauce are left?"),
    step(80, "-", 16, "-", 25, "marshmallows", "The bag had {a} marshmallows. Devin used {b} marshmallows. Then his brother used {c} marshmallows. How many marshmallows are left?"),
    step(75, "-", 14, "-", 19, "footballs", "The bin had {a} footballs. The morning practice used {b} footballs. The afternoon practice used {c} footballs. How many footballs are left in the bin?"),
    step(88, "-", 23, "-", 17, "scoops of birdseed", "Imani had {a} scoops of birdseed. She poured {b} scoops in the morning. She poured {c} scoops in the afternoon. How many scoops of birdseed are left?"),
    step(69, "-", 15, "-", 22, "caramel apples", "The booth had {a} caramel apples. It sold {b} caramel apples before the parade. It sold {c} caramel apples after the parade. How many caramel apples are left?"),
    step(97, "-", 28, "-", 31, "ice skates", "The rink had {a} ice skates. Morning skaters borrowed {b} ice skates. Afternoon skaters borrowed {c} ice skates. How many ice skates are left?"),
    step(84, "-", 19, "-", 26, "packs of seeds", "The shop had {a} packs of pumpkin seeds. It sold {b} packs in the morning. It sold {c} packs in the afternoon. How many packs of seeds are left?"),
    step(73, "-", 18, "-", 14, "wool socks", "The basket had {a} wool socks. The morning group took {b} wool socks. The afternoon group took {c} wool socks. How many wool socks are left?"),
    step(91, "-", 32, "-", 21, "hayride tickets", "The farm had {a} hayride tickets. The morning rides used {b} tickets. The afternoon rides used {c} tickets. How many hayride tickets are left?"),
    step(66, "-", 13, "-", 15, "bundles of firewood", "The porch had {a} bundles of firewood. The family burned {b} bundles at lunch. They burned {c} bundles at dinner. How many bundles of firewood are left?"),
    step(78, "-", 24, "-", 17, "bundles of corn stalks", "The stand had {a} bundles of corn stalks. The square used {b} bundles. The school used {c} bundles. How many bundles of corn stalks are left?"),
    step(59, "-", 12, "-", 18, "paper snowflakes", "The window had {a} paper snowflakes. The wind took down {b} paper snowflakes. Later it took down {c} more. How many paper snowflakes are left?"),
    step(86, "-", 27, "-", 16, "mini pumpkins", "The porch had {a} mini pumpkins. Priya gave {b} mini pumpkins to her class. She gave {c} mini pumpkins to neighbors. How many mini pumpkins are left?"),
]


def operation_sequence():
    """15 ++, 10 +-, 12 -+, and 13 --, spread across the packet."""
    cycle = ["++", "+-", "-+", "--", "++", "-+", "--", "++", "+-", "--"]
    sequence = cycle * 5
    sequence[9] = "-+"
    sequence[19] = "-+"
    return sequence


def build_raw():
    banks = {"++": PLUS_PLUS, "+-": PLUS_MINUS, "-+": MINUS_PLUS, "--": MINUS_MINUS}
    cursors = {kind: 0 for kind in banks}
    raw = []
    for kind in operation_sequence():
        raw.append(banks[kind][cursors[kind]])
        cursors[kind] += 1
    return raw


RAW_PROBLEMS = build_raw()


def main():
    problems = build_problems(RAW_PROBLEMS)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    write_student_packet(STUDENT_PDF, problems, TITLE)
    key_pages = write_answer_key(ANSWER_KEY_PDF, problems, TITLE)
    print(f"Wrote {STUDENT_PDF} ({STUDENT_PAGES} pages, {len(problems)} problems)")
    print(f"Wrote {ANSWER_KEY_PDF} ({key_pages} pages)")


if __name__ == "__main__":
    main()
