"""Write the painting briefs for the story's 22 big scenes, 12 of which also have a tall version for phones, and for the title.

    python3 scripts/scene-briefs.py

Each scene is repainted from the old one, so that everybody stays where the game
expects them, with the finished character sheets attached for the faces and clothes.
The briefs go to art/portraits/prompts, and the pictures to attach are listed in
art/portraits/scenes.json. art/portraits/README.md explains the rest.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "art/portraits"
PORTRAIT = ROOT / "public/assets/art/portrait"

FARIS = "Faris, with his cloud of fluffy curly chestnut-brown hair, round gold wire glasses, butter-yellow shirt, chocolate-brown trousers and orange bag strap"
SCENES: dict[str, tuple[list[str], str]] = {
    "cg-first-confession": (["aleem-p6", "alya"], "Twelve-year-old classmates in a sunny school corridor. Chubby Aleem hugs an exercise book, too shy to speak; Alya leans in with a bright, curious look. An innocent, funny, childhood moment, with a clear space between them."),
    "cg-graduation-promise": (["aleem-p6", "alya"], "The last day of primary school at golden hour, by the school gate. Aleem, short, round and chubby as on his sheet, with full cheeks, a round tummy and plump arms and legs, never slim, holds his backpack straps; Alya waves goodbye with a big smile. Long shadows, drifting leaves, a clear space between them."),
    "cg-wrong-message": (["aleem-young-home"], "Night. Young Aleem, short, round and chubby as on his sheet, with full cheeks, a soft chin, a round tummy and plump arms, never slim, sits alone on the edge of his bed, his face lit cold blue by a small old silver keypad phone, eyes wide with hurt. Both eyes look the same way, down at the phone, with the pupils parallel, never crossed. Warm light from the open door on the left."),
    "cg-faris-wingman": (["faris", "aleem-sec", "hana"], f"The shaded courtyard after a language class for students from different schools. On the right {FARIS}, talks to Hana with one palm open and a cheeky grin. Hana, in the middle, listens with an amused smile, her very long loose blue-black hair falling past her waist. Tall, thin Aleem waits behind them on the left, embarrassed, hands together. The two boys must look like two completely different people at a glance: hair, glasses, face, build and clothes."),
    "cg-server-night": (["aleem-home"], "Deep night in a small bedroom. Teenage Aleem, seen from the side, leans into the blue glow of his computer, building a world of blocks; the lamp makes a small warm pool on his open, ignored homework. The screen shows only abstract shapes."),
    "cg-hana-breakup": (["aleem-sec", "hana"], "An empty classroom after hours, grey-blue evening light. Aleem and Hana sit on opposite sides of a desk. She looks down, hands open, apologising; he listens, hurt and still. The table between them."),
    "cg-o-level-exam": (["aleem-sec"], "A silent examination hall, cold morning light. Aleem sits alone at a desk near us, pen on paper, tired and uncertain. The paper shows no readable writing."),
    "cg-results": (["aleem-sec"], "A nearly empty school hall. Aleem stands alone, holding a sheet of paper, eyes wet and lowered. The paper shows no readable writing. The big, cool space makes him look small."),
    # In the story this is a week after his confession. The boy she walks with is left out of frame on purpose.
    "cg-syafiqa-sighting": (["aleem-jc", "syafiqa"], "First day at a new college. In front on the left, Aleem in his white shirt and teal tie turns his head, surprised. Behind him on the right, Syafiqa walks along the sunny path, her high ponytail swinging, looking ahead."),
    "cg-shared-earpiece": (["aleem-jc", "syafiqa"], "Late afternoon on the bus home. Two tired college friends have dozed off upright in their own seats, sharing one pair of white wired earphones, one earbud each: one in his ear on the side nearer to her, one in her ear on the side nearer to him. That makes two earbuds in the whole picture, and their other ears are empty. The wire runs down to a phone on the seat. Her white shirt is loose, and her long pleated skirt covers her knees, unlike the old picture. Warm sun flickers through leaves. An innocent, quiet moment, heads apart."),
    "cg-zoo-distance": (["aleem-casual", "mei-lin-casual"], "A leafy path with a wooden shelter at the zoo. Aleem, on the left and nearer, looks down with his hands in his pockets. Mei Lin, much shorter, stands further away on the right, holding her elbow and looking elsewhere. The empty path between them says everything."),
    "cg-raya-first-sight": (["aleem-raya", "nadiah"], "A Hari Raya open house in a bright living room with green ketupat garlands and guests behind. Aleem, in navy baju Melayu, sees Nadiah for the first time; she looks back, a little surprised. The guests are soft and out of focus; the light falls on the two of them, standing well apart."),
    "cg-relationship-montage": (["aleem-ns", "nadiah"], "A collage of three memories, divided by thin clean slanted lines exactly as in the first picture: Aleem on the phone in his bunk at night, smiling; a phone on a blanket with blank message bubbles; and a sunny cafe where Aleem and Nadiah sit at a table, talking and laughing, hands to themselves."),
    "cg-close-friends-reveal": (["aleem-ns"], "Aleem sits on his bunk at night, frozen, his face drained. In front of him a hand holds up a phone with a photograph of two people talking at a theme park: a young woman with long loose dark hair, in a cream shirt and jeans, and a tall man seen from behind. The phone shows only that photograph, with no text."),
    "cg-uss-confession": (["aleem-uni", "jia-wen"], "Dusk in a theme-park plaza with lamps, palms and strings of lights. Aleem looks down at Jia Wen, gathering his courage; she looks up at him, listening, her hands clasped. They stand a little apart."),
    "cg-jia-wen-boyfriend": (["aleem-uni", "jia-wen"], "A bright university canteen. On the left Aleem stops, one hand on his backpack strap, as he sees Jia Wen on the right, laughing with her boyfriend, a tall Chinese student with soft side-parted brown hair, no glasses, and a slate-blue shirt. She and her boyfriend hold hands."),
    "cg-umrah-jabal-nur": (["aleem-umrah", "nadiah-umrah"], "Early light, high on a rocky mountain above a wide desert city. Aleem and Nadiah sit on separate rocks, well apart, talking calmly. Haze, blue distance, warm stone."),
    "cg-umrah-jabal-rahmah": (["aleem-umrah", "nadiah-umrah"], "Morning on a rocky hill with stone steps and a white pillar at the top. Aleem and Nadiah stand well apart and look at one another, kind and honest. Clear sky, a wide plain behind them."),
    "cg-nabawi-release": (["aleem-umrah"], "The vast, quiet prayer hall of a great mosque: white marble columns, striped arches, warm lamps, green carpet. Aleem sits cross-legged, eyes closed, hands on his knees, his face at peace for the first time in years."),
    "cg-parents-meeting": (["aleem-work", "nurulain"], "Lunch at a warm restaurant. On the left Aleem, in his sage-green shirt, speaks sincerely with one hand open. Beside him Nurul watches him with a proud smile. Across from them, her mother, a plump, motherly Malay woman with a warm rounded face in a full beige hijab, rests her chin on her hands, charmed; and her father, a slim Malay man with short greying hair, a neat moustache and a pale-blue shirt, listens kindly."),
    "cg-kallang-confession": (["aleem-umrah", "nurulain"], "Sunset by the Kallang River. Aleem and Nurul sit on a bench with a space between them. He turns to her, one hand open, finally saying it; she looks at him, eyes shining. Violet and coral sky, lights on the water."),
    "cg-wedding-planning": (["aleem-umrah", "nurulain"], "A sunlit cafe by the bay. Engaged and happy, Aleem leans on his hand and looks at Nurul with quiet love, as she smiles down at the notebook she is writing in. Two cups, loose papers with no readable writing, the city soft in the window."),
}

STYLE = (
    "Style: a key frame from a beautiful modern animated feature film. Hand-painted, with confident dark-brown linework on the people, rich painterly backgrounds with real depth, "
    "natural, believable skin tones that are never orange, glossy hair painted in locks, lively eyes, and cinematic light that tells the mood: strong direction, soft bounce, air and glow."
)
FIRST = "$imagegen Make exactly one image with the built-in image generation tool, using the attached pictures as references, then stop. Don't write code, don't edit files, don't make variations."
LAST = "Everyone is modestly dressed and shown with warmth and dignity. No text, badge, logo, watermark, border or interface. Every person is invented and drawn; nobody is based on a real person."
SHAPES = {"landscape": "Landscape, 16:9, 1536 by 864.", "portrait": "Portrait, 4:5, 1024 by 1280."}


def brief(cast: list[str], words: str, shape: str) -> str:
    sheets = "The next picture is the finished character sheet" if len(cast) == 1 else f"The next {len(cast)} pictures are the finished character sheets, in this order: " + ", ".join(cast)
    return "\n\n".join([
        FIRST,
        "Repaint a scene from a visual novel. The first attached picture is the old version: keep its composition exactly. Every person stays in the same place, at the same size, in the same pose, with the head in the same spot, and the furniture and the room stay where they are.",
        sheets + ". Copy the faces, hair, glasses and clothes from them exactly. Where the old picture differs, the sheets are right.",
        words,
        STYLE,
        f"{SHAPES[shape]} The picture runs to every edge.",
        LAST,
    ]) + "\n"


TITLE = {
    "landscape": "Landscape, 3:2, 1536 by 1024. The stone ledge runs straight across the whole picture, perfectly level, a little below the middle: at 55 percent of the height. The left half is open sky above and open water below, calm and uncluttered, because the title will be set there. He stands in the right third, his feet on the ledge, his head well below the top edge.",
    "portrait": "Portrait, 2:3, 1024 by 1536. The stone ledge runs straight across the whole picture, perfectly level, at 58 percent of the height. The top quarter is open sky, calm and uncluttered, because the title will be set there. He stands in the centre, his feet on the ledge, his head below the top quarter.",
}


def title(shape: str) -> str:
    return "\n\n".join([
        FIRST,
        "The title picture of a visual novel called Return to Me, WITHOUT any lettering. The first attached picture is the book cover: paint the same scene and the same idea again, with no words anywhere. The other two are the finished character sheets of the man and of the boy he used to be: they set the drawing style, the hair, the builds and the clothes.",
        "Sunset over the Kallang River in Singapore: a violet and coral sky, housing blocks and a low bridge on the far bank, lamps coming on, trees at the edges. A grown man, Aleem, seen from behind, stands at the edge of the water on a low stone ledge: tall and lean, short black hair, cream shirt with rolled sleeves, dark-navy trousers, pale shoes. "
        "Directly beneath him, still water mirrors everything upside down, but his reflection is the boy he used to be: small and round, seen from behind, in a light-blue school shirt, with a navy school backpack. Far off on the right-hand path stands a small figure of a woman in a dusty-rose hijab, cream tunic and long brown skirt, waiting.",
        TITLE[shape],
        STYLE + " Vast, quiet and hopeful.",
        LAST,
    ]) + "\n"


def main() -> None:
    folder = OUT / "prompts"
    folder.mkdir(parents=True, exist_ok=True)
    listing = {}
    for name, (cast, words) in SCENES.items():
        for shape in SHAPES if (PORTRAIT / f"{name}.webp").exists() else ("landscape",):
            slug = name if shape == "landscape" else f"{name}-portrait"
            (folder / f"{slug}.txt").write_text(brief(cast, words, shape))
            old = f"public/assets/art/{'cg' if shape == 'landscape' else 'portrait'}/{name}.webp (as it was in git at 7380f8a)"
            listing[slug] = {"old": old, "sheets": [f"{person}-1.avif" for person in cast]}
    for shape in TITLE:
        (folder / f"title-{shape}.txt").write_text(title(shape))
        listing[f"title-{shape}"] = {"old": None, "sheets": ["aleem-umrah-1.avif", "aleem-p6-1.avif"]}
    (OUT / "scenes.json").write_text(json.dumps(listing, indent=2) + "\n")
    print(f"{len(listing) - len(TITLE)} scenes and {len(TITLE)} title pictures")


if __name__ == "__main__":
    main()
