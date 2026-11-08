#!/usr/bin/env python3
"""Build fall-and-winter single-step 3-digit word-problem PDFs.

Writes a 20-page student packet (5 problems per page) and a separate
answer key into math/word-problems/. Stories are one operation only.
Every number in the story, and the answer, is from 0 to 999.
"""

from word_problems_onestep import (
    OUT_DIR,
    STUDENT_PAGES,
    build_problems,
    write_answer_key,
    write_student_packet,
)

TITLE = "Fall and Winter Word Problems"
STUDENT_PDF = OUT_DIR / "addition-subtraction-3-digit-fall-winter.pdf"
ANSWER_KEY_PDF = OUT_DIR / "addition-subtraction-3-digit-fall-winter-answer-key.pdf"


def story(a, op, b, unit, template):
    return {"a": a, "op": op, "b": b, "unit": unit, "template": template}


FALL_ADD = [
    story(248, "+", 175, "apples", "The orchard crew filled crates with {a} apples. Another crew added {b} apples. How many apples did the crews pick in all?"),
    story(316, "+", 249, "pumpkins", "The farm stand counted {a} pumpkins on Saturday and {b} pumpkins on Sunday. How many pumpkins did the stand count?"),
    story(127, "+", 406, "leaves", "Room A bagged {a} leaves. Room B bagged {b} leaves. How many leaves did the rooms bag altogether?"),
    story(482, "+", 198, "acorns", "Park workers collected {a} acorns along the path and {b} acorns under the oaks. How many acorns did they collect?"),
    story(153, "+", 267, "cups of cider", "The mill pressed {a} cups of cider from the morning load and {b} cups from the afternoon load. How many cups of cider did the mill press?"),
    story(530, "+", 186, "hay bales", "The north field gave {a} hay bales. The south field gave {b} hay bales. How many hay bales did the fields give in all?"),
    story(264, "+", 318, "ears of corn", "The harvest truck carried {a} ears of corn. Workers loaded {b} more ears. How many ears of corn are on the truck now?"),
    story(109, "+", 475, "pumpkin pies", "The town bake sale started with {a} pumpkin pies. Bakers brought {b} more pumpkin pies. How many pumpkin pies are at the sale now?"),
    story(347, "+", 228, "mums", "The greenhouse grew {a} yellow mums and {b} purple mums. How many mums did the greenhouse grow?"),
    story(186, "+", 390, "pinecones", "Hikers gathered {a} pinecones in the morning and {b} pinecones in the afternoon. How many pinecones did the hikers gather?"),
    story(425, "+", 167, "gourds", "A crate arrived with {a} gourds. The farmer added {b} gourds from the barn. How many gourds are in the crate now?"),
    story(218, "+", 354, "pears", "The orchard sold {a} pears at the gate and {b} pears in town. How many pears did the orchard sell?"),
    story(563, "+", 219, "leaf baskets", "Volunteers wove {a} leaf baskets on Friday and {b} leaf baskets on Saturday. How many leaf baskets did they weave?"),
    story(142, "+", 608, "walnuts", "The grove dropped {a} walnuts on the east side and {b} walnuts on the west side. How many walnuts dropped in all?"),
    story(374, "+", 185, "packs of seeds", "The co-op ordered {a} packs of fall seeds. Then it ordered {b} more packs. How many packs of seeds did the co-op order?"),
    story(291, "+", 436, "cider donuts", "The bakery fried {a} cider donuts for the school and {b} cider donuts for the market. How many cider donuts did the bakery fry?"),
    story(158, "+", 207, "squash", "The garden rows held {a} butternut squash and {b} acorn squash. How many squash were in the rows?"),
    story(640, "+", 129, "footballs", "The league owned {a} footballs. Schools donated {b} more footballs for fall games. How many footballs does the league have now?"),
    story(403, "+", 358, "rakes", "The town yard had {a} rakes. A hardware store gave {b} more rakes for the cleanup. How many rakes does the town have now?"),
    story(275, "+", 146, "caramel apples", "The festival booth dipped {a} caramel apples before noon and {b} caramel apples after noon. How many caramel apples did the booth dip?"),
    story(512, "+", 269, "bundles of corn stalks", "Decorators tied {a} bundles of corn stalks for the square and {b} bundles for the school. How many bundles of corn stalks did they tie?"),
    story(184, "+", 307, "jars of applesauce", "The cafeteria cooked {a} jars of applesauce. Families canned {b} more jars. How many jars of applesauce are there in all?"),
    story(336, "+", 458, "sunflowers", "The roadside patch had {a} sunflowers. The hill patch had {b} sunflowers. How many sunflowers were there altogether?"),
    story(127, "+", 580, "hayride tickets", "The farm printed {a} hayride tickets for students and {b} hayride tickets for families. How many hayride tickets did the farm print?"),
    story(469, "+", 214, "mini pumpkins", "The porch display used {a} mini pumpkins. The window display used {b} mini pumpkins. How many mini pumpkins did the displays use?"),
]

FALL_SUB = [
    story(830, "-", 275, "apples", "The cold storage room held {a} apples. Stores ordered {b} apples. How many apples are still in storage?"),
    story(704, "-", 186, "pumpkins", "The wagon held {a} pumpkins at dawn. Visitors chose {b} pumpkins. How many pumpkins are still on the wagon?"),
    story(960, "-", 412, "leaves", "The curb pile had {a} leaves. The truck hauled away {b} leaves. How many leaves are still in the pile?"),
    story(645, "-", 189, "acorns", "The feeder box held {a} acorns. Squirrels carried off {b} acorns. How many acorns are left in the box?"),
    story(851, "-", 237, "cups of cider", "The kettle held {a} cups of cider. Guests were served {b} cups. How many cups of cider are left in the kettle?"),
    story(520, "-", 298, "hay bales", "The loft held {a} hay bales. Ranchers moved {b} hay bales to the pasture. How many hay bales are left in the loft?"),
    story(913, "-", 406, "ears of corn", "The silo count showed {a} ears of corn. The mill took {b} ears of corn. How many ears of corn are left?"),
    story(738, "-", 365, "pumpkin pies", "The community supper had {a} pumpkin pies. Guests were served {b} pumpkin pies. How many pumpkin pies are left?"),
    story(682, "-", 154, "mums", "The sidewalk stand had {a} mums. Shoppers carried home {b} mums. How many mums are left at the stand?"),
    story(407, "-", 178, "pinecones", "The nature table had {a} pinecones. Students took {b} pinecones for projects. How many pinecones are left on the table?"),
    story(990, "-", 546, "gourds", "The barn shelf held {a} gourds. The market took {b} gourds. How many gourds are left on the shelf?"),
    story(814, "-", 479, "pears", "The packing house had {a} pears. Trucks delivered {b} pears to stores. How many pears are left at the packing house?"),
    story(763, "-", 328, "leaf baskets", "The supply room had {a} leaf baskets. Teachers checked out {b} baskets. How many leaf baskets are left in the room?"),
    story(556, "-", 289, "walnuts", "The drying rack held {a} walnuts. Bakers used {b} walnuts. How many walnuts are left on the rack?"),
    story(941, "-", 617, "packs of seeds", "The warehouse had {a} packs of fall seeds. Stores bought {b} packs. How many packs of seeds are left?"),
    story(628, "-", 193, "cider donuts", "The tray rack held {a} cider donuts. The lunch line took {b} cider donuts. How many cider donuts are left?"),
    story(875, "-", 246, "squash", "The root cellar stored {a} squash. The kitchen used {b} squash. How many squash are left in the cellar?"),
    story(430, "-", 165, "footballs", "The equipment room had {a} footballs. Teams took {b} footballs to practice. How many footballs are left in the room?"),
    story(900, "-", 508, "rakes", "The cleanup crew started with {a} rakes. Workers kept {b} rakes out on the lawns. How many rakes were returned to the shed?"),
    story(712, "-", 386, "caramel apples", "The cooler held {a} caramel apples. The evening crowd bought {b} caramel apples. How many caramel apples are left?"),
    story(584, "-", 129, "bundles of corn stalks", "The truck bed held {a} bundles of corn stalks. Main Street used {b} bundles. How many bundles of corn stalks are left?"),
    story(846, "-", 467, "jars of applesauce", "The pantry shelves held {a} jars of applesauce. The supper used {b} jars. How many jars of applesauce are left?"),
    story(673, "-", 318, "sunflowers", "The festival fence had {a} sunflowers. Visitors took {b} sunflowers home. How many sunflowers are left on the fence?"),
    story(359, "-", 186, "hayride tickets", "The ticket box had {a} hayride tickets. Riders used {b} tickets. How many hayride tickets are left?"),
    story(924, "-", 705, "mini pumpkins", "The craft room had {a} mini pumpkins. Classes used {b} mini pumpkins for centerpieces. How many mini pumpkins are left?"),
]

WINTER_ADD = [
    story(215, "+", 348, "mittens", "The coat drive collected {a} mittens on the opening weekend and {b} mittens on the weekend after that. How many mittens did the drive collect?"),
    story(164, "+", 279, "cups of cocoa", "The ski lodge poured {a} cups of cocoa for skiers and {b} cups for families by the fire. How many cups of cocoa did the lodge pour?"),
    story(407, "+", 156, "sleds", "The rental hut had {a} sleds. A shop delivered {b} more sleds. How many sleds does the hut have now?"),
    story(238, "+", 194, "logs", "The woodpile had {a} logs. Neighbors added {b} logs from their yards. How many logs are in the woodpile now?"),
    story(521, "+", 163, "scarves", "Knitters finished {a} scarves in December and {b} scarves in January. How many scarves did the knitters finish?"),
    story(186, "+", 405, "knit hats", "The gym lost-and-found held {a} knit hats. The office added {b} knit hats from the bus. How many knit hats are there now?"),
    story(92, "+", 147, "boots", "The cabin porch had {a} boots. Skiers set down {b} more boots. How many boots are on the porch now?"),
    story(354, "+", 228, "snowballs", "The fort team stacked {a} snowballs. The other team stacked {b} snowballs. How many snowballs did the teams stack in all?"),
    story(613, "+", 178, "ornaments", "The community tree had {a} ornaments. Classes hung {b} more ornaments. How many ornaments are on the tree now?"),
    story(149, "+", 306, "winter cards", "The post office took in {a} winter cards in the morning and {b} winter cards in the afternoon. How many winter cards came in that day?"),
    story(270, "+", 415, "scoops of birdseed", "The park shed stored {a} scoops of birdseed. Rangers added {b} more scoops. How many scoops of birdseed are in the shed now?"),
    story(188, "+", 263, "marshmallows", "The cocoa station had {a} marshmallows. A new bag added {b} marshmallows. How many marshmallows does the station have now?"),
    story(436, "+", 127, "snow shovels", "City crews had {a} snow shovels. The hardware store loaned {b} more snow shovels. How many snow shovels do the crews have now?"),
    story(305, "+", 249, "blankets", "The warming center had {a} blankets. A church brought {b} more blankets. How many blankets does the center have now?"),
    story(172, "+", 418, "icicles", "Scientists counted {a} icicles on the school and {b} icicles on the library. How many icicles did they count in all?"),
    story(254, "+", 167, "ice skates", "The rink shop owned {a} ice skates. It bought {b} more ice skates. How many ice skates does the shop own now?"),
    story(481, "+", 209, "cocoa packets", "The camp kitchen stored {a} cocoa packets. A delivery brought {b} more cocoa packets. How many cocoa packets are stored now?"),
    story(118, "+", 356, "wreaths", "Volunteers made {a} pine wreaths and {b} holly wreaths. How many wreaths did the volunteers make?"),
    story(390, "+", 275, "bells", "The parade floats had {a} bells. Marchers carried {b} more bells. How many bells were in the parade?"),
    story(143, "+", 508, "pinecones", "Crafters sorted {a} pinecones for wreaths and {b} pinecones for garlands. How many pinecones did the crafters sort?"),
    story(267, "+", 184, "candy canes", "The nurse's jar had {a} candy canes. The office jar had {b} candy canes. How many candy canes were in the jars?"),
    story(329, "+", 246, "paper snowflakes", "The blue class cut {a} paper snowflakes. The green class cut {b} paper snowflakes. How many paper snowflakes did the classes cut?"),
    story(156, "+", 380, "bundles of firewood", "The cabin started the week with {a} bundles of firewood. A truck brought {b} more bundles. How many bundles of firewood are there now?"),
    story(448, "+", 135, "earmuffs", "The winter shop sewed {a} earmuffs last month and {b} earmuffs this month. How many earmuffs did the shop sew?"),
]

WINTER_SUB = [
    story(608, "-", 274, "mittens", "The donation bin held {a} mittens. Shelters took {b} mittens. How many mittens are left in the bin?"),
    story(795, "-", 458, "cups of cocoa", "The lodge had cocoa for {a} cups. Guests drank {b} cups. How many cups of cocoa can the lodge still serve?"),
    story(486, "-", 197, "sleds", "The hill rental started with {a} sleds. Riders took {b} sleds down the slope. How many sleds are still at the hut?"),
    story(863, "-", 535, "logs", "The lodge woodpile had {a} logs. Fires used {b} logs during the storm. How many logs are left?"),
    story(312, "-", 148, "scarves", "The coatroom had {a} scarves. Students wore {b} scarves to recess. How many scarves are left in the coatroom?"),
    story(957, "-", 624, "knit hats", "The charity table had {a} knit hats. Families chose {b} knit hats. How many knit hats are left?"),
    story(740, "-", 396, "boots", "The drying rack held {a} boots. Skiers put on {b} boots. How many boots are left on the rack?"),
    story(571, "-", 215, "snowballs", "The snow fort had {a} snowballs ready. The team threw {b} snowballs. How many snowballs are left?"),
    story(664, "-", 287, "ornaments", "The storage tub held {a} ornaments. Decorators hung {b} ornaments. How many ornaments are left in the tub?"),
    story(889, "-", 346, "winter cards", "The class stack had {a} winter cards. Students delivered {b} winter cards. How many winter cards are left to deliver?"),
    story(425, "-", 178, "scoops of birdseed", "The feeder barrel held {a} scoops of birdseed. Rangers used {b} scoops. How many scoops of birdseed are left?"),
    story(932, "-", 516, "marshmallows", "The party had {a} marshmallows. Guests used {b} marshmallows in cocoa. How many marshmallows are left?"),
    story(503, "-", 268, "snow shovels", "The garage had {a} snow shovels. Blocks of the town borrowed {b} snow shovels. How many snow shovels are left in the garage?"),
    story(776, "-", 439, "blankets", "The closet held {a} blankets. The night crew set out {b} blankets. How many blankets are left in the closet?"),
    story(618, "-", 254, "icicles", "The barn roof had {a} icicles. A warm afternoon melted {b} icicles. How many icicles are left?"),
    story(980, "-", 367, "ice skates", "The rink cage held {a} ice skates. Skaters checked out {b} ice skates. How many ice skates are left in the cage?"),
    story(542, "-", 186, "cocoa packets", "The pantry had {a} cocoa packets. The weekend trips used {b} cocoa packets. How many cocoa packets are left?"),
    story(824, "-", 305, "wreaths", "The market stall had {a} wreaths. Shoppers bought {b} wreaths. How many wreaths are left?"),
    story(471, "-", 198, "bells", "The parade bin had {a} bells. Float builders used {b} bells. How many bells are left in the bin?"),
    story(693, "-", 227, "pinecones", "The craft bins held {a} pinecones. Wreath makers used {b} pinecones. How many pinecones are left?"),
    story(368, "-", 175, "candy canes", "The holiday jars held {a} candy canes. Visitors took {b} candy canes. How many candy canes are left?"),
    story(915, "-", 602, "paper snowflakes", "The hallway had {a} paper snowflakes. A draft took down {b} paper snowflakes. How many paper snowflakes are still up?"),
    story(807, "-", 463, "bundles of firewood", "The woodshed held {a} bundles of firewood. Cabins burned {b} bundles. How many bundles of firewood are left?"),
    story(754, "-", 418, "earmuffs", "The shop shelf had {a} earmuffs. Customers bought {b} earmuffs. How many earmuffs are left?"),
    story(536, "-", 289, "wool socks", "The mitten basket also held {a} wool socks. Children took {b} wool socks. How many wool socks are left?"),
    story(972, "-", 156, "hand warmers", "The trail hut stored {a} hand warmers. Hikers took {b} hand warmers. How many hand warmers are left?"),
]


def build_raw():
    """Same mix as the 2-digit packet: 49 additions and 51 subtractions."""
    raw = []
    for index in range(24):
        raw.extend([FALL_ADD[index], FALL_SUB[index], WINTER_ADD[index], WINTER_SUB[index]])
    raw.extend([FALL_ADD[24], FALL_SUB[24], WINTER_SUB[24], WINTER_SUB[25]])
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
