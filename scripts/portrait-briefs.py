"""Write the painting brief for every expression sheet, and the list cut-sheet.py reads.

    python3 scripts/portrait-briefs.py

The cast is described once, here. Each brief is saved in art/portraits/prompts and
the sheets in art/portraits/sheets.json. art/portraits/README.md explains how the
sheets are painted.
"""
from __future__ import annotations

import json
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "art/portraits"

ALEEM_FACE = (
    "a Malay Singaporean {age} with natural medium-brown skin (a soft rosy brown in the light, plum-brown in the shade, never orange), "
    "thick straight black eyebrows, gentle dark-brown eyes, a straight nose and a shy mouth. "
    "Short, thick, soft blue-black hair, neat at the sides, with volume on top and a tousled fringe that sweeps across his forehead to one side. "
    "Slim dark RECTANGULAR glasses"
)
MAN = ALEEM_FACE.format(age="man in his {years}") + ". Tall and lean, with a long face, a defined jaw and a kind, slightly tired look."

FAMILIES: dict[str, dict] = {
    "faris": {
        "height": 850, "key": "magenta",
        "who": "Faris, a cheerful Malay schoolboy of fifteen. Short and round, with full cheeks, dimples and a wide, easy grin. "
               "A big soft cloud of fluffy, curly dark-CHESTNUT-brown hair that puffs out above his ears and tumbles over his forehead. "
               "Large perfectly ROUND glasses with thin gold wire rims. Light honey-tan skin, a round button nose, bushy brows that move with every joke. "
               "He must look nothing like the other boy in the attached pictures, who has short straight black hair and rectangular dark glasses.",
        "wears": "the uniform of a different school from everyone else's: a pale butter-yellow short-sleeved shirt, untucked, top button open over a white T-shirt, "
                 "plain chocolate-brown long trousers, an orange digital watch, and the wide rust-orange strap of a canvas messenger bag across his chest, the bag resting at his hip.",
        "poses": {
            "neutral": "one hand holding the bag strap, eyebrows up, a small knowing smile",
            "teasing": "one palm turned up towards somebody beside him, one eyebrow raised, a mischievous sideways grin",
            "encouraging": "a warm, open smile, one fist raised at chest height as if to say you can do it",
            "confident": "chin up, eyes half closed with pride, thumb pointing at his own chest, a smug grin",
        },
    },
    "aleem-sec": {
        "height": 1019, "key": "green",
        "who": "Teenage Aleem, " + ALEEM_FACE.format(age="schoolboy of fifteen") + ". He has just had a growth spurt: tall, thin, long neck, narrow shoulders, still a soft boyish face.",
        "wears": "a plain white short-sleeved school shirt with one chest pocket, tucked into navy long trousers with a black belt. No badge, no tie.",
        "poses": {
            "neutral": "arms relaxed, quiet and attentive",
            "smile": "a small, real smile that reaches his eyes",
            "nervous": "one hand rubbing the back of his neck, an uncertain half smile, eyes sliding away",
            "embarrassed": "one hand pressed flat on his chest, cheeks a little pink, a crooked, awkward smile",
            "confused": "head tilted, one eyebrow up, mouth slightly open, one hand half raised",
            "defensive": "arms folded, frowning, chin pulled in",
            "guilty": "looking down, shoulders rounded, one hand holding his other arm",
            "tired": "shoulders low, heavy eyelids, faint shadows under his eyes",
            "devastated": "eyes wet, brows drawn together, lips pressed tight, arms hanging",
        },
    },
    "aleem-p6": {
        "height": 900, "key": "green",
        "who": "Young Aleem, " + ALEEM_FACE.format(age="boy of twelve") + ". Short and round, with chubby cheeks, a soft chin and big bright eyes.",
        "wears": "a light-blue short-sleeved primary-school shirt with one chest pocket, tucked into navy long trousers. No badge, no tie.",
        "poses": {
            "neutral": "arms at his sides, politely attentive", "smile": "a shy closed-mouth smile",
            "cheerful": "laughing with his eyes squeezed into happy curves, one hand lifted in a small wave",
            "surprised": "eyes wide, mouth a small o, both hands coming up", "nervous": "fingers fiddling together in front of him, a wobbly smile",
            "reflective": "looking aside, thoughtful, one hand at his chin",
        },
    },
    "aleem-young-home": {
        "height": 900, "key": "green",
        "who": "Young Aleem, " + ALEEM_FACE.format(age="boy of twelve") + ". Short and round, with chubby cheeks, a soft chin and big bright eyes.",
        "wears": "home clothes: a loose oatmeal T-shirt with a navy collar band and dark navy long trousers.",
        "poses": {
            "neutral": "arms at his sides, calm", "smile": "a hopeful, private smile, a small old silver keypad phone held in both hands",
            "waiting": "looking down at the small old silver keypad phone in one hand, lips pressed together, expectant",
            "startled": "eyes wide, shoulders up, the small old silver keypad phone held close", "hurt": "eyes shining, lower lip tight, looking down, arms hanging",
        },
    },
    "aleem-home": {
        "height": 1019, "key": "green",
        "who": "Teenage Aleem, " + ALEEM_FACE.format(age="schoolboy of fifteen") + ". Tall and thin, with a long neck, narrow shoulders and a soft boyish face.",
        "wears": "home clothes: a plain dark-navy T-shirt and loose dark-grey track trousers.",
        "poses": {
            "focused": "leaning in slightly, one hand at his chin, eyes narrowed in concentration", "proud": "a bright, satisfied grin, one fist closed in a small victory",
            "distracted": "glancing sideways, a guilty little smile", "overwhelmed": "both hands gripping his hair, eyes wide behind his glasses",
            "regretful": "head bowed, one hand over his brow under his glasses", "numb": "staring at nothing, face empty, arms hanging",
        },
    },
    "aleem-jc": {
        "height": 1050, "key": "magenta",
        "who": "Aleem at seventeen, " + ALEEM_FACE.format(age="student of seventeen") + ". Very tall and slim, a longer face, broader shoulders than before.",
        "wears": "a white short-sleeved college shirt, a plain muted-teal tie, charcoal trousers and a black belt. No badge.",
        "poses": {
            "neutral": "arms relaxed, attentive", "smile": "an easy, warm smile", "nervous": "adjusting his tie with one hand, a tight smile",
            "uncertain": "one hand holding his other elbow, brows slightly raised, unsure", "hurt": "looking down and away, jaw tight, eyes hurt",
            "focused": "looking down at an open notebook in one hand, pen in the other", "tired": "rubbing one eye under his glasses, shoulders low",
            "relieved": "eyes closed, breathing out, one hand flat on his chest, a grateful smile",
        },
    },
    "aleem-casual": {
        "height": 1050, "key": "magenta",
        "who": "Aleem at nineteen, " + ALEEM_FACE.format(age="young man of nineteen") + ". Very tall and slim.",
        "wears": "an open forest-green overshirt with sleeves rolled to the elbow, a cream T-shirt and dark-navy chinos.",
        "poses": {
            "neutral": "arms relaxed, looking across at a friend", "smile": "a warm smile, one hand on the strap of a small dark backpack",
            "patient": "listening, head tipped, a mild, kind smile with his hands in his pockets", "frustrated": "looking away, jaw tight, one hand gripping the back of his neck",
        },
    },
    "aleem-ns": {
        "height": 1049, "key": "magenta",
        "who": "Aleem at twenty in National Service, " + ALEEM_FACE.format(age="young man of twenty") + ", but here his hair is cropped very short all over. Tall, lean and fitter than before.",
        "wears": "a plain dark-olive T-shirt tucked into matching olive field trousers with a dark webbing belt. No insignia, no name, no weapon.",
        "poses": {
            "neutral": "standing straight, arms at his sides", "proud": "shoulders back, a quiet, proud smile", "warm": "a soft, private smile, eyes gentle",
            "stunned": "eyes wide, lips parted, frozen", "hurt": "brows drawn, eyes wet, holding himself still", "numb": "empty stare, face slack, arms hanging",
        },
    },
    "aleem-raya": {
        "height": 1049, "key": "green",
        "who": "Aleem at twenty, " + ALEEM_FACE.format(age="young man of twenty") + ". Tall and lean, short neat hair.",
        "wears": "a deep-navy baju Melayu with small gold buttons at the stand collar, long sleeves, and a navy-and-silver songket samping wrapped from waist to mid thigh over navy trousers.",
        "poses": {"shy-smile": "a bashful smile, eyes lowered for a moment, hands together in front", "awed": "lips parted, eyes wide and soft, quite still, as if the room had gone quiet"},
    },
    "aleem-uni-arrival": {
        "height": 1049, "key": "magenta",
        "who": "Aleem at twenty-one, " + ALEEM_FACE.format(age="young man of twenty-one") + ". Tall and lean.",
        "wears": "an open slate-teal overshirt with rolled sleeves, a white T-shirt and charcoal trousers, a dark backpack strap on one shoulder.",
        "poses": {
            "neutral": "hands relaxed, taking everything in", "guarded": "one hand gripping the backpack strap, wary eyes",
            "overwhelmed": "eyes wide, shoulders raised, one hand at his collar", "frozen": "rigid, staring, lips parted",
            "breathless": "leaning forward a little, one hand pressed to his chest, struggling for air, sweat at his temple",
        },
    },
    "aleem-uni": {
        "height": 1049, "key": "magenta",
        "who": "Aleem at twenty-three, " + ALEEM_FACE.format(age="young man of twenty-three") + ". Tall and lean, more sure of himself.",
        "wears": "an open forest-green overshirt with sleeves rolled to the elbow, a cream T-shirt and dark-navy chinos.",
        "poses": {
            "neutral": "arms relaxed, friendly", "smile": "a bright, open smile", "amused": "laughing under his breath, one hand near his mouth",
            "nervous": "one hand rubbing the back of his neck, an uncertain smile", "jealous": "looking sideways, lips pressed, hands pushed into his pockets",
            "hurt": "looking down, eyes sad behind his glasses, shoulders low",
        },
    },
    "aleem-work": {
        "height": 1049, "key": "magenta",
        "who": "Aleem, " + MAN.format(years="late twenties"),
        "wears": "a sage-green button-up shirt with sleeves rolled to the elbow, tucked into charcoal trousers.",
        "poses": {
            "neutral": "one hand in his pocket, polite and calm", "smile": "a warm smile, holding a plain cream mug", "nervous": "fingers at his collar, a careful smile",
            "hurt": "looking down, brows drawn, lips tight", "drained": "eyes half closed, shoulders dropped, one hand on the back of his neck",
        },
    },
    "aleem-travel": {
        "height": 1048, "key": "magenta",
        "who": "Aleem, " + MAN.format(years="late twenties"),
        "wears": "an open warm-cream overshirt with rolled sleeves, a deep-teal T-shirt and dark-navy trousers, a travel backpack strap on one shoulder.",
        "poses": {"tired": "heavy eyelids, a worn but gentle look", "tentative": "one hand on the backpack strap, a careful, questioning half smile", "hopeful": "looking up and ahead, a light, quiet smile"},
    },
    "aleem-umrah": {
        "height": 1049, "key": "magenta",
        "who": "Aleem, " + MAN.format(years="late twenties"),
        "wears": "an open warm-cream overshirt with rolled sleeves, a deep-teal T-shirt and dark-navy trousers.",
        "poses": {
            "neutral": "arms relaxed, attentive", "warm": "a soft, warm smile, eyes kind", "surprised": "eyebrows up, lips parted, one hand half raised",
            "reflective": "looking down and aside, thoughtful, hands loosely together", "relieved": "eyes closed, face calm, one hand resting on his heart, a small smile",
            "resolved": "looking straight ahead, steady and clear-eyed, shoulders open",
        },
    },
    "alya": {
        "height": 930, "key": "green", "full": True,
        "who": "Alya, a lively Malay schoolgirl of twelve with warm brown skin, a heart-shaped face, large bright dark eyes and round cheeks. Long black hair in two thick braids tied with small yellow ribbons, wispy fringe.",
        "wears": "a light-blue short-sleeved primary-school blouse, a navy pleated skirt that covers her knees, white ankle socks and black school shoes. No badge.",
        "poses": {
            "neutral": "hands behind her back, bright and attentive", "smile": "a sunny smile, hands clasped in front", "playful": "leaning forward a little, one finger raised, a cheeky grin",
            "shy": "holding the end of one braid, looking down with a small smile", "hopeful": "hands together at her chest, eyes shining",
        },
    },
    "alya-young-home": {
        "height": 930, "key": "green", "full": True,
        "who": "Alya, a Malay girl of twelve with warm brown skin, a heart-shaped face, large bright dark eyes and round cheeks. Long black hair in two thick braids, wispy fringe.",
        "wears": "modest home clothes: a loose lilac long tunic with elbow sleeves, navy long trousers and flat sandals.",
        "poses": {
            "startled": "eyes wide, one hand over her mouth, a small old pink keypad phone in the other hand", "apologetic": "hands clasped tight in front, brows pinched, looking up in regret",
            "sad": "head bowed, eyes lowered, hands holding each other",
        },
    },
    "hana": {
        "height": 999, "key": "green",
        "who": "Hana, a tall, calm Malay schoolgirl of fifteen with light golden-brown skin, a slim oval face, long lashes and a small beauty mark under her left eye. "
               "Very long, straight, blue-black hair worn loose past her waist, parted at the side and tucked behind one ear. Slim OVAL glasses with thin silver rims.",
        "wears": "a plain white short-sleeved school blouse and a long navy pleated skirt. No badge, no tie.",
        "poses": {
            "neutral": "hands folded in front, quietly observant", "curious": "head tilted, interested, lifting the outer corner of her glasses frame between finger and thumb, the hand beside her temple and well away from her nose", "smile": "a gentle, real smile",
            "shy": "a hand tucking her hair behind her ear, eyes lowered, a small smile", "supportive": "leaning in a little, warm eyes, one palm open", "concerned": "brows drawn together, one hand at her collar",
            "disappointed": "looking away, lips pressed, arms folded loosely", "distant": "turned slightly away, face closed, eyes elsewhere", "apologetic": "hands clasped, brows raised in the middle, a sad half smile",
        },
    },
    "syafiqa": {
        "height": 997, "key": "magenta",
        "who": "Syafiqa, a tall, sporty Malay student of seventeen with deep warm-brown skin, high cheekbones, bright almond eyes, full brows and an open, confident face. No glasses. "
               "Long wavy black hair pulled back in a high, swinging ponytail with a few loose strands.",
        "wears": "a white short-sleeved college blouse, a plain muted-teal tie and a charcoal pleated skirt that covers her knees. No badge.",
        "poses": {
            "neutral": "one hand on the strap of a dark schoolbag, relaxed", "smile": "a broad, friendly smile", "amused": "laughing, eyes creased, the back of one hand near her mouth",
            "sleepy": "heavy eyelids, a lazy smile, one hand rubbing her eye", "attentive": "leaning in, eyes on somebody, listening", "gentle-firm": "a kind but steady look, one palm lowered as if to say let's stop here",
        },
    },
    "mei-lin-jc": {
        "height": 860, "key": "magenta",
        "who": "Mei Lin, a very short, cute Chinese Singaporean student of seventeen with fair skin, a small round face, a tiny nose and bright brown eyes. "
               "Dark-brown hair in two low, loose bunches over her shoulders with a straight blunt fringe. Big ROUND glasses with thick tortoiseshell frames.",
        "wears": "a white short-sleeved college blouse, a plain muted-teal tie and a charcoal pleated skirt that covers her knees. No badge.",
        "poses": {
            "neutral": "holding a ring file against her chest, calm", "amused": "a small dry smile, one eyebrow up", "focused": "looking down at an open notebook, pen near her lips",
            "supportive": "a warm smile, one small fist raised in encouragement", "disappointed": "eyes down, shoulders low, holding a folded paper",
        },
    },
    "mei-lin-casual": {
        "height": 860, "key": "magenta",
        "who": "Mei Lin, a very short, cute Chinese Singaporean young woman of nineteen with fair skin, a small round face, a tiny nose and bright brown eyes. "
               "Dark-brown hair in two low, loose bunches over her shoulders with a straight blunt fringe. Big ROUND glasses with thick tortoiseshell frames.",
        "wears": "a roomy pale-lemon short-sleeved blouse worn untucked over the hips, loose, wide, straight-legged dark-navy trousers with no curves showing, and a small canvas daypack.",
        "poses": {
            "neutral": "hands on the daypack straps, calm", "smile": "a relaxed, sweet smile", "animated": "talking happily, both hands drawing something in the air",
            "guarded": "one arm across herself holding her elbow, a careful, polite look",
        },
    },
    "nadiah": {
        "height": 1010, "key": "green",
        "who": "Nadiah, a graceful Malay woman of twenty with light golden-brown skin, a soft oval face, calm hooded eyes with long lashes and a serene smile. She wears a full hijab; no hair, neck or ears show.",
        "wears": "for Hari Raya: a flowing dusty-blue hijab draped over her shoulders and chest, a loose ivory baju kurung with fine blue-grey floral embroidery at the cuffs and hem, and a matching long skirt. Everything opaque and loose.",
        "poses": {
            "neutral": "hands folded in front, composed", "warm": "a soft, welcoming smile", "amused": "a quick laugh, fingers near her lips", "thoughtful": "eyes lowered to one side, lips closed", "guarded": "a polite, closed look, one hand holding the other wrist",
        },
    },
    "nadiah-umrah": {
        "height": 977, "key": "magenta",
        "who": "Nadiah, a graceful Malay woman in her late twenties with light golden-brown skin, a soft oval face, calm hooded eyes with long lashes. She wears a full hijab; no hair, neck or ears show.",
        "wears": "a flowing dusty-blue hijab draped over her shoulders and chest, a long open sea-green outer robe with wide sleeves over an ivory tunic and loose ivory trousers. Everything opaque and loose.",
        "poses": {
            "neutral": "hands folded in front, calm", "warm": "a warm, easy smile", "amused": "smiling with a small laugh, eyes bright", "hesitant": "lips parted, about to speak, one hand half raised", "wistful": "looking away into the distance, a faint, sad smile",
        },
    },
    "jia-wen": {
        "height": 861, "key": "green",
        "who": "Jia Wen, a short, cute Chinese Singaporean university student of twenty with fair skin, rosy cheeks, a small pointed chin and big sparkling dark eyes. No glasses. A swingy black chin-length bob with one side tucked behind her ear and a small red hair clip.",
        "wears": "an open coral-red short-sleeved shirt over a cream T-shirt, high-waisted dark-blue jeans and the straps of a small backpack.",
        "poses": {
            "neutral": "thumbs under the backpack straps, bright", "smile": "a big, dimpled smile", "amused": "giggling, one hand covering her mouth", "surprised": "eyes round, mouth open, both hands up", "concerned": "brows pinched, head tilted, one hand reaching out a little",
        },
    },
    "claire": {
        "height": 977, "key": "green",
        "who": "Claire, a relaxed, witty Chinese Singaporean office worker in her late twenties with fair, lightly freckled skin, an angular face, narrow lively eyes and an amused mouth. No glasses. Medium-brown hair in a low messy bun with loose strands around her face, small silver earrings.",
        "wears": "a periwinkle-blue button-up shirt with sleeves rolled to the elbow, tucked into charcoal tailored trousers, a plain lanyard with a blank card.",
        "poses": {
            "neutral": "holding a plain mug, easy and friendly", "smile": "an open smile", "amused": "a sideways grin, one eyebrow raised", "firm": "serious and kind, arms loosely folded, looking straight at somebody", "reflective": "looking aside, thoughtful, one hand at her collarbone",
        },
    },
    "imran": {
        "height": 1028, "key": "green",
        "who": "Imran, a solid, good-humoured Malay man in his early thirties with tan skin, a broad square face, a short neat full beard and laughing eyes. No glasses. Wavy black hair swept back. Broad shoulders, sturdy build, nothing like slim Aleem.",
        "wears": "a rust-brown open-collared shirt with sleeves rolled over strong forearms and stone-coloured trousers, a travel pouch strap across his chest.",
        "poses": {"neutral": "thumb hooked in the pouch strap, steady and calm", "encouraging": "a big, reassuring smile, one hand out as if to clap a friend on the shoulder"},
    },
    "mariam": {
        "height": 956, "key": "green",
        "who": "Kak Mariam, a motherly Malay woman of forty-five with medium-brown skin, a full round face, laugh lines and twinkling eyes. She wears a full hijab; no hair, neck or ears show.",
        "wears": "a wide plum-mauve hijab over her shoulders and chest, a loose dusty-pink long tunic and a taupe skirt. Everything opaque and loose.",
        "poses": {"neutral": "hands folded in front, kindly", "warm": "a wide, welcoming smile, one hand beckoning", "encouraging": "nodding, one hand on her heart, eyes bright"},
    },
    "yusuf": {
        "height": 1028, "key": "magenta",
        "who": "Abang Yusuf, an easygoing Malay man of fifty with brown skin, a long lined face, a short grey beard, crow's feet and a gentle smile. He wears a plain white kopiah. Slightly stooped, comfortable belly.",
        "wears": "a loose pale-grey long-sleeved kurta to the thigh with small buttons, and dark trousers.",
        "poses": {"neutral": "hands folded in front, at ease", "warm": "a crinkled, fatherly smile, one hand resting on his chest"},
    },
    "nurulain": {
        "height": 947, "key": "green",
        "who": "Nurulain, called Nurul, a Malay Singaporean woman in her late twenties with warm golden-brown skin, a soft round face, large expressive dark-brown eyes, full natural brows, a small rounded nose, a dimple in one cheek and a famously bright smile. She wears a full hijab; no hair, neck or ears show.",
        "wears": "a soft dusty-rose hijab draped generously over her shoulders and chest, a loose warm-cream long-sleeved tunic and a long, full mocha-brown skirt. Everything opaque and loose.",
        "poses": {
            "neutral": "hands folded in front, a tiny welcoming smile", "curious": "head tilted, eyes bright, lips parted as if to ask something", "amused": "laughing openly, showing her bright smile, one hand near her chin",
            "warm": "a radiant, tender smile, eyes soft", "guarded": "a polite, careful look, one hand holding the other forearm", "anxious": "fingers knotted together, brows drawn, looking down",
            "moved": "eyes shining with happy tears, one hand on her heart, a trembling smile",
        },
    },
}

KEYS = {"green": "pure green, RGB 0, 255, 0", "magenta": "pure magenta, RGB 255, 0, 255"}
STYLE = (
    "Style: hand-painted characters like key frames from a beautiful modern animated feature film, in the drawing style of the attached pictures but richer. "
    "Confident, clean dark-brown linework that varies in weight; soft painterly cel shading with gentle gradients; natural, believable skin tones, never orange or yellow; "
    "glossy hair painted in locks with soft highlights; lively, detailed eyes with catchlights; real folds and stitching in the cloth. "
    "Natural, appealing proportions. One light for everyone: soft and warm from the upper left, muted plum shadows, a thin pale rim on the right side."
)
WORDS = {1: "once", 2: "twice", 3: "three times"}


# The same person at another age or in other clothes: painted from the family that settled their face.
SAME_PERSON = {
    **{name: "aleem-sec" for name in FAMILIES if name.startswith("aleem-") and name != "aleem-sec"},
    "alya-young-home": "alya", "mei-lin-casual": "mei-lin-jc", "nadiah-umrah": "nadiah",
}


def split(names: list[str]) -> list[list[str]]:
    """At most three to a sheet, and never one alone at the end."""
    sheets = [names[at:at + 3] for at in range(0, len(names), 3)]
    if len(sheets) > 1 and len(sheets[-1]) == 1:
        sheets[-1].insert(0, sheets[-2].pop())
    return sheets


def references(name: str, number: int) -> str:
    if number > 1:
        return ("The first attached picture shows this person's finished design. Match it exactly: the same face, hair, colours, clothes and scale. "
                "The second shows somebody else from the same story, only for the drawing style.")
    if name in SAME_PERSON:
        return ("The first attached picture is the old artwork. Use it only for the clothes; don't copy its face, its drawing or its colours. "
                "The second is this same person's finished design, perhaps at another age or in other clothes. Match the face, the hair, the glasses if there are any, the skin and the drawing exactly, "
                "changed only as far as the age and the words above ask.")
    return ("The first attached picture shows this person in the old artwork: use it only for who they are, and follow the words above wherever they differ. Don't copy its drawing or its colours. "
            "The other attached picture is a finished sheet of somebody else from the same story. Match its drawing exactly: the same linework, the same painterly shading in skin, hair and cloth, the same warm light and pale rim. "
            "But this is a different person, with a different face.")


def brief(name: str, family: dict, names: list[str], number: int) -> str:
    count = len(names)
    lines = [
        "$imagegen Make exactly one image with the built-in image generation tool, using the attached pictures as references, then stop. Don't write code, don't edit files, don't make variations.",
        "",
        f"A character sheet for a visual novel: the same person painted {WORDS[count]}, side by side, ready to be cut out. Everybody in it is an invented, drawn character. Nobody is based on a real person.",
        "",
        family["who"] + " Exactly the same face, hair, body and clothes in every figure.",
        "",
        "Clothes: " + family["wears"],
        "",
        f"The {count} figures, from left to right:",
        *[f"{index}. {family['poses'][name][0].upper()}{family['poses'][name][1:]}." for index, name in enumerate(names, 1)],
        "",
        f"Layout: landscape, 1536 by 1024. {count} separate figures in one row, all at exactly the same scale, with their eyes on the same level. "
        "A clear, empty gap between them: nobody touches or overlaps, and every hand and elbow stays inside its own column. "
        "Each one stands in a relaxed three-quarter view, turned slightly towards the right-hand side of the picture. "
        + ("The whole body is in the picture, from a small gap above the hair down to the shoes, just above the bottom edge."
           if family.get("full") else
           "There is a small gap above the hair. The figure fills the height, and the bottom edge of the picture cuts it off at the knees, at the same place on every figure."),
        "",
        f"Background: perfectly flat, plain {KEYS[family['key']]}, edge to edge. No shadow, floor, gradient, outline or glow, and none of that colour on the figure.",
        "",
        STYLE,
        "",
        references(name, number),
        "",
        "Everyone is modestly dressed and shown with warmth and dignity. No text, badge, logo, watermark, border or scenery.",
    ]
    return "\n".join(lines) + "\n"


def main() -> None:
    (OUT / "prompts").mkdir(parents=True, exist_ok=True)
    listing = {}
    for name, family in FAMILIES.items():
        sheets = []
        for number, names in enumerate(split(list(family["poses"])), 1):
            (OUT / "prompts" / f"{name}-{number}.txt").write_text(brief(name, family, names, number))
            sheets.append({"file": f"{name}-{number}.avif", "expressions": names})
        listing[name] = {"height": family["height"], **({"full": True} if family.get("full") else {}), "sheets": sheets}
    (OUT / "sheets.json").write_text(json.dumps({"families": listing}, indent=2) + "\n")
    print(f"{len(listing)} families, {sum(len(f['sheets']) for f in listing.values())} sheets, {sum(len(f['poses']) for f in FAMILIES.values())} expressions")


if __name__ == "__main__":
    main()
