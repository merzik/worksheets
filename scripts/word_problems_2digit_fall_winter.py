#!/usr/bin/env python3
"""Build fall-and-winter single-step 2-digit word-problem PDFs.

Writes a 20-page student packet (5 problems per page) and a separate
answer key into math/word-problems/. Stories are one operation only.
Every number in the story, and the answer, is two digits (10-99).
"""

from word_problems_2digit import (
    OUT_DIR,
    STUDENT_PAGES,
    build_problems,
    write_answer_key,
    write_student_packet,
)

TITLE = "Fall and Winter Word Problems"
STUDENT_PDF = OUT_DIR / "addition-subtraction-2-digit-fall-winter.pdf"
ANSWER_KEY_PDF = OUT_DIR / "addition-subtraction-2-digit-fall-winter-answer-key.pdf"


def story(a, op, b, unit, template):
    return {"a": a, "op": op, "b": b, "unit": unit, "template": template}


# 25 fall additions. a, b, and the sum are all 10-99.
FALL_ADD = [
    story(27, "+", 18, "apples", "Nora picked {a} apples in the orchard. She picked {b} more apples after lunch. How many apples did Nora pick in all?"),
    story(36, "+", 25, "pumpkins", "Leo saw {a} pumpkins by the fence. He saw {b} more pumpkins in the field. How many pumpkins did Leo see in all?"),
    story(14, "+", 52, "leaves", "Ava raked {a} brown leaves and {b} yellow leaves. How many leaves did Ava rake in all?"),
    story(43, "+", 39, "acorns", "The class gathered {a} acorns on Monday and {b} acorns on Tuesday. How many acorns did the class gather?"),
    story(21, "+", 46, "cups of cider", "The cider stand poured {a} cups in the morning and {b} cups in the afternoon. How many cups of cider did the stand pour?"),
    story(58, "+", 17, "hay bales", "A wagon held {a} hay bales. Farmers loaded {b} more hay bales. How many hay bales are on the wagon now?"),
    story(33, "+", 41, "ears of corn", "Mia picked {a} ears of corn. Her dad picked {b} ears of corn. How many ears of corn did they pick in all?"),
    story(19, "+", 64, "pumpkin pies", "The bakery baked {a} pumpkin pies. Then the bakers baked {b} more pumpkin pies. How many pumpkin pies did they bake?"),
    story(45, "+", 28, "mums", "Rosa planted {a} mums along the walk. She planted {b} more mums by the steps. How many mums did Rosa plant?"),
    story(16, "+", 53, "pinecones", "Owen put {a} pinecones in a bag. Nina added {b} pinecones. How many pinecones are in the bag now?"),
    story(62, "+", 29, "gourds", "A market table had {a} gourds. A farmer added {b} more gourds. How many gourds are on the table now?"),
    story(24, "+", 35, "pears", "Sam picked {a} pears. Eli picked {b} pears. How many pears did they pick altogether?"),
    story(37, "+", 48, "leaf baskets", "The morning class filled {a} leaf baskets. The afternoon class filled {b} leaf baskets. How many leaf baskets did they fill in all?"),
    story(51, "+", 22, "walnuts", "Jade found {a} walnuts under the oak tree. She found {b} more walnuts by the gate. How many walnuts did Jade find?"),
    story(18, "+", 67, "packs of seeds", "The shop had {a} packs of pumpkin seeds. A box with {b} more packs arrived. How many packs of seeds does the shop have now?"),
    story(44, "+", 15, "cider donuts", "The fall fair had {a} cider donuts. Bakers brought {b} more cider donuts. How many cider donuts does the fair have now?"),
    story(29, "+", 36, "squash", "Ben cut {a} squash from the vines. Later he cut {b} more squash. How many squash did Ben cut in all?"),
    story(13, "+", 74, "footballs", "The gym closet had {a} footballs. The coach brought {b} more footballs for the fall game. How many footballs are there now?"),
    story(56, "+", 38, "rakes", "The shed had {a} rakes. Workers stored {b} more rakes after the leaf cleanup. How many rakes are in the shed now?"),
    story(31, "+", 42, "caramel apples", "The booth sold {a} caramel apples before the parade and {b} caramel apples after it. How many caramel apples did the booth sell?"),
    story(47, "+", 26, "bundles of corn stalks", "The farm stand stacked {a} bundles of corn stalks. A truck brought {b} more bundles. How many bundles of corn stalks are there now?"),
    story(15, "+", 63, "jars of applesauce", "The class jarred {a} jars of applesauce. Families brought {b} more jars. How many jars of applesauce does the class have?"),
    story(68, "+", 19, "sunflowers", "The field had {a} sunflowers. Gardeners planted {b} more sunflowers. How many sunflowers are in the field now?"),
    story(22, "+", 54, "hayride tickets", "The farm sold {a} hayride tickets in the morning and {b} hayride tickets in the afternoon. How many hayride tickets did the farm sell?"),
    story(35, "+", 49, "mini pumpkins", "Priya counted {a} mini pumpkins on the porch. She set out {b} more mini pumpkins. How many mini pumpkins are on the porch now?"),
]

# 25 fall subtractions. a, b, and the difference are all 10-99.
FALL_SUB = [
    story(83, "-", 27, "apples", "The tree had {a} apples. Pickers took {b} apples. How many apples are left on the tree?"),
    story(70, "-", 35, "pumpkins", "The patch had {a} pumpkins. Families chose {b} pumpkins. How many pumpkins are left in the patch?"),
    story(96, "-", 41, "leaves", "Ava had a pile of {a} leaves. She bagged {b} leaves. How many leaves are still in the pile?"),
    story(64, "-", 18, "acorns", "A squirrel had {a} acorns. It ate {b} acorns. How many acorns does the squirrel have left?"),
    story(85, "-", 23, "cups of cider", "The stand had {a} cups of cider. Visitors drank {b} cups. How many cups of cider are left?"),
    story(52, "-", 29, "hay bales", "The barn stored {a} hay bales. Horses were fed {b} hay bales. How many hay bales are left?"),
    story(91, "-", 40, "ears of corn", "The crate held {a} ears of corn. Cooks used {b} ears of corn. How many ears of corn are left?"),
    story(73, "-", 36, "pumpkin pies", "The bakery had {a} pumpkin pies. Customers bought {b} pumpkin pies. How many pumpkin pies are left?"),
    story(68, "-", 15, "mums", "Rosa had {a} mums in pots. She gave away {b} mums. How many mums does Rosa have left?"),
    story(40, "-", 17, "pinecones", "Owen collected {a} pinecones. He used {b} pinecones for a craft. How many pinecones does Owen have left?"),
    story(99, "-", 54, "gourds", "The market had {a} gourds. Shoppers bought {b} gourds. How many gourds are left?"),
    story(81, "-", 47, "pears", "The bowl had {a} pears. The class ate {b} pears. How many pears are left in the bowl?"),
    story(76, "-", 32, "leaf baskets", "The school had {a} leaf baskets. Classes took {b} baskets outside. How many leaf baskets are left inside?"),
    story(55, "-", 28, "walnuts", "Jade had {a} walnuts. She cracked {b} walnuts for a snack. How many walnuts does Jade have left?"),
    story(94, "-", 61, "packs of seeds", "The shop had {a} packs of pumpkin seeds. It sold {b} packs. How many packs of seeds are left?"),
    story(62, "-", 19, "cider donuts", "The fair had {a} cider donuts. People bought {b} cider donuts. How many cider donuts are left?"),
    story(87, "-", 24, "squash", "Ben had {a} squash in the wheelbarrow. He sold {b} squash. How many squash are left?"),
    story(43, "-", 16, "footballs", "The team had {a} footballs. Players took {b} footballs to the field. How many footballs are left in the bin?"),
    story(90, "-", 50, "rakes", "The shed had {a} rakes. Neighbors borrowed {b} rakes. How many rakes are left in the shed?"),
    story(71, "-", 38, "caramel apples", "The booth had {a} caramel apples. It sold {b} caramel apples. How many caramel apples are left?"),
    story(58, "-", 12, "bundles of corn stalks", "The stand had {a} bundles of corn stalks. Decorators used {b} bundles. How many bundles of corn stalks are left?"),
    story(84, "-", 46, "jars of applesauce", "The pantry had {a} jars of applesauce. Families took {b} jars home. How many jars of applesauce are left?"),
    story(67, "-", 31, "sunflowers", "The field had {a} sunflowers. Visitors cut {b} sunflowers. How many sunflowers are left in the field?"),
    story(35, "-", 18, "hayride tickets", "The farm had {a} hayride tickets ready to sell. It sold {b} tickets. How many hayride tickets are still for sale?"),
    story(92, "-", 70, "mini pumpkins", "The porch had {a} mini pumpkins. Priya gave {b} mini pumpkins to friends. How many mini pumpkins are left?"),
]

# 24 winter additions.
WINTER_ADD = [
    story(41, "+", 17, "mittens", "Hana had {a} mittens in the lost-and-found box. She found {b} more mittens. How many mittens are in the box now?"),
    story(23, "+", 58, "cups of cocoa", "The cafe served {a} cups of cocoa before the snow and {b} cups after the snow started. How many cups of cocoa did the cafe serve?"),
    story(34, "+", 25, "sleds", "There were {a} sleds at the top of the hill and {b} sleds at the bottom. How many sleds were on the hill in all?"),
    story(16, "+", 39, "logs", "Theo stacked {a} logs by the fireplace. He carried in {b} more logs. How many logs did Theo stack?"),
    story(52, "+", 31, "scarves", "The closet had {a} scarves. Kids hung up {b} more scarves. How many scarves are in the closet now?"),
    story(28, "+", 47, "knit hats", "The winter fair had {a} knit hats on the front table and {b} knit hats on the back table. How many knit hats were there in all?"),
    story(11, "+", 46, "boots", "The mudroom had {a} boots. Guests set down {b} more boots. How many boots are in the mudroom now?"),
    story(39, "+", 54, "snowballs", "Kai rolled {a} snowballs for a fort. Amir rolled {b} snowballs. How many snowballs did they roll in all?"),
    story(63, "+", 14, "ornaments", "Cora had {a} ornaments in a box. She found {b} more ornaments in the attic. How many ornaments does Cora have now?"),
    story(17, "+", 65, "winter cards", "Luis wrote {a} winter cards. His sister wrote {b} winter cards. How many winter cards did they write in all?"),
    story(45, "+", 32, "scoops of birdseed", "Imani poured {a} scoops of birdseed into the feeder. She poured {b} more scoops. How many scoops of birdseed did Imani pour?"),
    story(26, "+", 59, "marshmallows", "Devin put {a} marshmallows in his cocoa. His brother put {b} marshmallows in his own cocoa. How many marshmallows did they use?"),
    story(71, "+", 18, "snow shovels", "The school had {a} snow shovels. The town donated {b} more snow shovels. How many snow shovels does the school have now?"),
    story(48, "+", 37, "blankets", "The shelter had {a} warm blankets. Neighbors brought {b} more blankets. How many blankets does the shelter have now?"),
    story(12, "+", 55, "icicles", "Wes counted {a} icicles on the front roof and {b} icicles on the back roof. How many icicles did Wes count?"),
    story(33, "+", 29, "ice skates", "The rink had {a} ice skates to lend. A shop sent {b} more ice skates. How many ice skates does the rink have now?"),
    story(64, "+", 23, "cocoa packets", "The kitchen had {a} cocoa packets. Cooks bought {b} more cocoa packets. How many cocoa packets are in the kitchen now?"),
    story(19, "+", 28, "wreaths", "The shop window had {a} wreaths. The owner hung {b} more wreaths. How many wreaths are in the window now?"),
    story(42, "+", 36, "bells", "The sleigh had {a} bells. Riders added {b} more bells. How many bells are on the sleigh now?"),
    story(57, "+", 16, "pinecones", "Sofia glued {a} pinecones on winter wreaths. She glued {b} more pinecones. How many pinecones did Sofia use?"),
    story(25, "+", 41, "candy canes", "The jar had {a} candy canes. Noah added {b} candy canes. How many candy canes are in the jar now?"),
    story(38, "+", 45, "paper snowflakes", "The class cut {a} paper snowflakes. Then they cut {b} more paper snowflakes. How many paper snowflakes did the class cut?"),
    story(14, "+", 73, "bundles of firewood", "Dad stacked {a} bundles of firewood. Uncle stacked {b} more bundles. How many bundles of firewood did they stack?"),
    story(46, "+", 27, "earmuffs", "The booth sold {a} earmuffs in the morning and {b} earmuffs in the afternoon. How many earmuffs did the booth sell?"),
]

# 26 winter subtractions.
WINTER_SUB = [
    story(60, "-", 27, "mittens", "Hana had {a} mittens. She gave {b} mittens to classmates. How many mittens does Hana have left?"),
    story(79, "-", 45, "cups of cocoa", "The cafe had {a} cups of cocoa ready. Customers drank {b} cups. How many cups of cocoa are left?"),
    story(48, "-", 19, "sleds", "The hill had {a} sleds. Riders took {b} sleds home. How many sleds are left on the hill?"),
    story(86, "-", 53, "logs", "Theo had {a} logs in the woodpile. He burned {b} logs. How many logs are left?"),
    story(31, "-", 14, "scarves", "The closet had {a} scarves. Children wore {b} scarves outside. How many scarves are left in the closet?"),
    story(95, "-", 62, "knit hats", "The fair had {a} knit hats. Shoppers bought {b} knit hats. How many knit hats are left?"),
    story(74, "-", 39, "boots", "The mudroom had {a} boots. People put on {b} boots. How many boots are left in the mudroom?"),
    story(57, "-", 21, "snowballs", "Kai and Amir had {a} snowballs by the fort. They threw {b} snowballs. How many snowballs are left?"),
    story(66, "-", 28, "ornaments", "Cora had {a} ornaments. She hung {b} ornaments on the tree. How many ornaments does Cora have left?"),
    story(88, "-", 34, "winter cards", "Luis had {a} winter cards. He mailed {b} winter cards. How many winter cards does Luis have left?"),
    story(42, "-", 17, "scoops of birdseed", "Imani had {a} scoops of birdseed. Birds ate {b} scoops. How many scoops of birdseed are left?"),
    story(93, "-", 51, "marshmallows", "The bag had {a} marshmallows. Devin used {b} marshmallows for cocoa. How many marshmallows are left?"),
    story(50, "-", 26, "snow shovels", "The school had {a} snow shovels. Crews took {b} snow shovels outside. How many snow shovels are left inside?"),
    story(77, "-", 43, "blankets", "The shelter had {a} blankets. Workers handed out {b} blankets. How many blankets are left?"),
    story(61, "-", 25, "icicles", "The roof had {a} icicles. The sun melted {b} icicles. How many icicles are left?"),
    story(98, "-", 36, "ice skates", "The rink had {a} ice skates. Skaters borrowed {b} ice skates. How many ice skates are left?"),
    story(54, "-", 18, "cocoa packets", "The kitchen had {a} cocoa packets. Cooks used {b} cocoa packets. How many cocoa packets are left?"),
    story(82, "-", 30, "wreaths", "The shop had {a} wreaths. It sold {b} wreaths. How many wreaths are left?"),
    story(47, "-", 19, "bells", "The sleigh had {a} bells. Then {b} bells fell off on the trail. How many bells are left on the sleigh?"),
    story(69, "-", 22, "pinecones", "Sofia had {a} pinecones for her wreaths. She used {b} pinecones. How many pinecones does Sofia have left?"),
    story(36, "-", 17, "candy canes", "The jar had {a} candy canes. Noah ate {b} candy canes. How many candy canes are left?"),
    story(91, "-", 60, "paper snowflakes", "The window had {a} paper snowflakes. A breeze blew {b} paper snowflakes down. How many paper snowflakes are left?"),
    story(80, "-", 46, "bundles of firewood", "The porch had {a} bundles of firewood. The family burned {b} bundles. How many bundles of firewood are left?"),
    story(75, "-", 41, "earmuffs", "The booth had {a} earmuffs. It sold {b} earmuffs. How many earmuffs are left?"),
    story(53, "-", 28, "wool socks", "The basket had {a} wool socks. Kids took {b} wool socks. How many wool socks are left?"),
    story(97, "-", 15, "hand warmers", "The cabin had {a} hand warmers. Hikers took {b} hand warmers. How many hand warmers are left?"),
]


def build_raw():
    """Mix seasons and operations so neither one clumps on a page.

    Twenty-four rounds of fall add, fall sub, winter add, winter sub,
    then one fall add, one fall sub, and two winter subs. That is
    49 additions and 51 subtractions.
    """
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
