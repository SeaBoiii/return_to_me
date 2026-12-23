# The repainted cast and scenes

In December 2026 the characters, the big scenes and the title picture were
painted again, so that everybody looks drawn by one artist, has natural skin
tones, and can be told apart at a glance. The story, its order and its voices did
not change. The 57 backgrounds are the earlier ones.

The change that started it: Faris looked exactly like Aleem. The story says that
he is "short and round, with fluffy hair, glasses", and that the students of the
language class kept their own schools' uniforms. So Faris now has a cloud of
curly chestnut hair, round gold glasses, his own face, and another school's
butter-yellow shirt and brown trousers.

## What is here

| | |
|---|---|
| `sheets/` | The paintings. Each shows one person two or three times, on flat green or magenta. |
| `sheets.json` | Which expression each figure is, and how tall the person stands in the game. |
| `scenes.json` | Which old picture and which sheets each scene was painted from. |
| `prompts/` | The exact words used for every picture. |

`scripts/portrait-briefs.py` describes the cast once and writes the briefs for the
sheets. `scripts/scene-briefs.py` does the same for the scenes and the title. To
change someone's look, change it there, so the next picture of them agrees.

## Painting more

Pictures come from Codex CLI's built-in image tool, on the owner's ChatGPT plan:

    codex exec --skip-git-repo-check --sandbox read-only -C <empty folder> -i <picture> -i <picture> - < art/portraits/prompts/<name>.txt

- **A first sheet** (`<person>-1`): attach the person's old sprites, then a finished sheet for the drawing style.
- **Later sheets** (`-2`, `-3`): attach the person's own first sheet, then the same style sheet.
- **A scene**: attach the old scene, then the sheets that `scenes.json` lists, in that order.

Look at every picture before using it: hands, glasses, the right face, no writing.

## Into the game

    python3 scripts/cut-sheet.py            # cut out every sheet, or name one person
    python3 scripts/chapter-thumbnails.py   # the chapter cards use the scenes
    npm run art:content                     # new fingerprints, so readers get the new pictures

`cut-sheet.py` needs numpy, Pillow and opencv-python-headless. It removes the
background, matches the size of every head to the person's first figure, and sets
each on the 768 × 1152 canvas at the height the story was staged for. That keeps
Aleem at 183 cm beside Nurul at 165 cm. `--check` only checks the finished files.
