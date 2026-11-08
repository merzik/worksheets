#!/usr/bin/env python3
"""Build fall-and-winter multi-step 3-digit word-problem PDFs.

Writes a 10-page student packet (5 problems per page) and a separate
answer key into math/word-problems/. Each story is two steps. Every
number in the story, both middle steps, and the answer is from 0 to 999.
"""

from word_problems import (
    OUT_DIR,
    STUDENT_PAGES,
    build_problems,
    write_answer_key,
    write_student_packet,
)

TITLE = "Fall and Winter Word Problems"
STUDENT_PDF = OUT_DIR / "addition-subtraction-3-digit-multistep-fall-winter.pdf"
ANSWER_KEY_PDF = OUT_DIR / "addition-subtraction-3-digit-multistep-fall-winter-answer-key.pdf"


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


PLUS_PLUS = [
    step(248, "+", 36, "+", 75, "apples", "The orchard had {a} apples in crates. Workers picked {b} more apples. Then they picked {c} more apples. How many apples are there now?"),
    step(150, "+", 125, "+", 80, "mittens", "The coat drive had {a} mittens. The Saturday collection added {b} mittens. The Sunday collection added {c} mittens. How many mittens does the drive have now?"),
    step(310, "+", 142, "+", 96, "bags of leaves", "The trucks hauled {a} bags of leaves. The next street added {b} bags. The last street added {c} bags. How many bags of leaves did the trucks haul?"),
    step(86, "+", 214, "+", 155, "cups of cocoa", "The lodge served {a} cups of cocoa in the morning. It served {b} cups at lunch. It served {c} cups in the evening. How many cups of cocoa did the lodge serve?"),
    step(420, "+", 63, "+", 118, "acorns", "Park bins held {a} acorns. Visitors added {b} acorns. Students added {c} acorns. How many acorns are in the bins now?"),
    step(175, "+", 208, "+", 64, "sleds", "The town program had {a} sleds. A neighborhood donated {b} sleds. A shop donated {c} sleds. How many sleds does the program have now?"),
    step(90, "+", 340, "+", 127, "pumpkin pies", "The supper started with {a} pumpkin pies. Bakers brought {b} more pumpkin pies. Another kitchen brought {c} more pumpkin pies. How many pumpkin pies are there now?"),
    step(260, "+", 185, "+", 44, "logs", "The woodpile had {a} logs. Neighbors added {b} logs. The ranger added {c} logs. How many logs are in the woodpile now?"),
    step(134, "+", 276, "+", 85, "pinecones", "Crafters had {a} pinecones. Hikers brought {b} pinecones. The park donated {c} pinecones. How many pinecones do the crafters have now?"),
    step(305, "+", 112, "+", 190, "scarves", "Knitters had finished {a} scarves. They finished {b} more scarves. Then they finished {c} more scarves. How many scarves have the knitters finished?"),
    step(48, "+", 226, "+", 315, "pears", "The stand sold {a} pears in the morning. It sold {b} pears at lunch. It sold {c} pears in the afternoon. How many pears did the stand sell?"),
    step(180, "+", 95, "+", 240, "knit hats", "The fair table had {a} knit hats. A club added {b} knit hats. A store added {c} knit hats. How many knit hats are on the table now?"),
    step(412, "+", 70, "+", 163, "gourds", "The barn had {a} gourds. The field crew brought {b} gourds. The garden crew brought {c} gourds. How many gourds are in the barn now?"),
    step(225, "+", 138, "+", 56, "snowballs", "The blue team stacked {a} snowballs. The red team stacked {b} snowballs. Together they stacked {c} more snowballs. How many snowballs did they stack?"),
    step(160, "+", 204, "+", 119, "leaf baskets", "Volunteers wove {a} leaf baskets. They wove {b} more baskets after lunch. They wove {c} more baskets in the evening. How many leaf baskets did they weave?"),
]

PLUS_MINUS = [
    step(420, "+", 185, "-", 96, "pumpkins", "The patch counted {a} pumpkins. The farmer brought {b} more pumpkins from the barn. Families chose {c} pumpkins. How many pumpkins are left?"),
    step(250, "+", 160, "-", 75, "blankets", "The center had {a} blankets. A church brought {b} more blankets. The night crew set out {c} blankets. How many blankets are left in the closet?"),
    step(318, "+", 247, "-", 129, "cups of cider", "The kettle held {a} cups of cider. The mill added {b} more cups. Guests drank {c} cups. How many cups of cider are left?"),
    step(140, "+", 390, "-", 205, "ornaments", "The tub had {a} ornaments. The attic box added {b} ornaments. Decorators hung {c} ornaments. How many ornaments are left in the tub?"),
    step(506, "+", 88, "-", 174, "walnuts", "The rack held {a} walnuts. Pickers added {b} walnuts. Bakers used {c} walnuts. How many walnuts are left?"),
    step(275, "+", 214, "-", 163, "winter cards", "The stack had {a} winter cards. Students wrote {b} more winter cards. They delivered {c} winter cards. How many winter cards are left?"),
    step(190, "+", 360, "-", 248, "hay bales", "The loft had {a} hay bales. The field crew added {b} hay bales. Ranchers moved {c} hay bales to the pasture. How many hay bales are left in the loft?"),
    step(432, "+", 105, "-", 86, "snow shovels", "The garage had {a} snow shovels. The store loaned {b} more snow shovels. Crews took {c} snow shovels out. How many snow shovels are left in the garage?"),
    step(164, "+", 278, "-", 95, "mums", "The greenhouse had {a} mums. It grew {b} more mums. Shoppers bought {c} mums. How many mums are left?"),
    step(380, "+", 146, "-", 217, "scoops of birdseed", "The shed had {a} scoops of birdseed. Rangers added {b} scoops. Feeders used {c} scoops. How many scoops of birdseed are left?"),
]

MINUS_PLUS = [
    step(640, "-", 175, "+", 86, "apples", "Storage held {a} apples. Stores took {b} apples. A late picking added {c} apples. How many apples are in storage now?"),
    step(800, "-", 246, "+", 120, "cocoa packets", "The camp had {a} cocoa packets. Weekend trips used {b} cocoa packets. A delivery brought {c} more cocoa packets. How many cocoa packets are there now?"),
    step(530, "-", 118, "+", 95, "cider donuts", "The rack held {a} cider donuts. The lunch line took {b} cider donuts. Bakers fried {c} more cider donuts. How many cider donuts are on the rack now?"),
    step(915, "-", 380, "+", 64, "boots", "The lodge had {a} boots in the drying room. Skiers put on {b} boots. A bus group set down {c} more boots. How many boots are in the drying room now?"),
    step(470, "-", 205, "+", 148, "ears of corn", "The silo count was {a} ears of corn. The mill took {b} ears of corn. A truck brought {c} more ears. How many ears of corn are there now?"),
    step(760, "-", 294, "+", 83, "earmuffs", "The shop had {a} earmuffs. Customers bought {b} earmuffs. Workers sewed {c} more earmuffs. How many earmuffs does the shop have now?"),
    step(355, "-", 96, "+", 210, "rakes", "The town had {a} rakes. Workers took {b} rakes out to the lawns. The hardware store gave {c} more rakes. How many rakes does the town have now?"),
    step(680, "-", 425, "+", 77, "bells", "The parade bin had {a} bells. Floats used {b} bells. A shop donated {c} more bells. How many bells are in the bin now?"),
    step(512, "-", 163, "+", 240, "squash", "The cellar had {a} squash. The kitchen used {b} squash. The garden added {c} more squash. How many squash are in the cellar now?"),
    step(900, "-", 518, "+", 36, "candy canes", "The holiday jars held {a} candy canes. Visitors took {b} candy canes. A donor added {c} candy canes. How many candy canes are in the jars now?"),
    step(428, "-", 157, "+", 305, "sunflowers", "The fence had {a} sunflowers. Visitors took {b} sunflowers home. Gardeners added {c} more sunflowers. How many sunflowers are on the fence now?"),
    step(250, "-", 84, "+", 196, "wreaths", "The stall had {a} wreaths. Shoppers bought {b} wreaths. Volunteers made {c} more wreaths. How many wreaths does the stall have now?"),
]

MINUS_MINUS = [
    step(900, "-", 240, "-", 185, "jars of applesauce", "The shelves held {a} jars of applesauce. The supper used {b} jars. The lunch program used {c} jars. How many jars of applesauce are left?"),
    step(850, "-", 175, "-", 260, "marshmallows", "The party had {a} marshmallows. The morning cocoa used {b} marshmallows. The evening cocoa used {c} marshmallows. How many marshmallows are left?"),
    step(730, "-", 128, "-", 206, "footballs", "The league had {a} footballs. Saturday games used {b} footballs. Sunday games used {c} footballs. How many footballs are left?"),
    step(640, "-", 95, "-", 214, "ice skates", "The rink cage held {a} ice skates. The morning session checked out {b} ice skates. The afternoon session checked out {c} ice skates. How many ice skates are left?"),
    step(580, "-", 146, "-", 97, "packs of seeds", "The warehouse had {a} packs of fall seeds. City stores bought {b} packs. Farm stores bought {c} packs. How many packs of seeds are left?"),
    step(990, "-", 305, "-", 188, "hand warmers", "The hut stored {a} hand warmers. Morning hikers took {b} hand warmers. Afternoon hikers took {c} hand warmers. How many hand warmers are left?"),
    step(760, "-", 220, "-", 165, "caramel apples", "The cooler held {a} caramel apples. The noon crowd bought {b} caramel apples. The evening crowd bought {c} caramel apples. How many caramel apples are left?"),
    step(470, "-", 83, "-", 126, "wool socks", "The basket held {a} wool socks. The early bus group took {b} wool socks. The late bus group took {c} wool socks. How many wool socks are left?"),
    step(820, "-", 354, "-", 209, "hayride tickets", "The farm printed {a} hayride tickets. Morning rides used {b} tickets. Afternoon rides used {c} tickets. How many hayride tickets are left?"),
    step(615, "-", 142, "-", 78, "bundles of firewood", "The woodshed held {a} bundles of firewood. Cabins burned {b} bundles during the day. They burned {c} bundles at night. How many bundles of firewood are left?"),
    step(540, "-", 167, "-", 155, "bundles of corn stalks", "The truck held {a} bundles of corn stalks. Main Street used {b} bundles. The school used {c} bundles. How many bundles of corn stalks are left?"),
    step(380, "-", 96, "-", 84, "paper snowflakes", "The hallway had {a} paper snowflakes. A draft took down {b} paper snowflakes. Students took down {c} more. How many paper snowflakes are still up?"),
    step(705, "-", 218, "-", 163, "mini pumpkins", "The craft room had {a} mini pumpkins. The morning classes used {b} mini pumpkins. The afternoon classes used {c} mini pumpkins. How many mini pumpkins are left?"),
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
