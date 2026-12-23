# The repainted cast and scenes

In December 2026 all 28 character sets, the 22 big scenes and the title picture
were painted again, so that everybody looks drawn by one artist, has natural skin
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
| `sheets/` | The characters. Each painting shows one person two or three times, on flat green or magenta. |
| `scenes/` | The big scenes and the title. `-portrait` is the tall version that phones show. |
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

Codex takes PNG or JPEG, so pass it a PNG copy of a sheet. The sheets are kept as
AVIF with full-resolution colour (`quality=88, subsampling="4:4:4"`), because WebP
halves the colour and leaves a pink or green line around hair.

Look at every picture before using it: hands, glasses, the right face, no writing.
One was corrected by hand: in `scenes/cg-o-level-exam.avif` the white shirt and the paper had
come out pink, so their colour was set to match the shirt in `cg-results`.
Students are dressed loosely and simply, and nobody is posed to be looked at.

## Into the game

    python3 scripts/cut-sheet.py            # cut out every sheet, or name one person
    python3 scripts/place-scenes.py         # the scenes and the title, or name one
    python3 scripts/mobile-art.py rebaseline && python3 scripts/mobile-art.py process
    python3 scripts/chapter-thumbnails.py   # the chapter cards use the scenes
    npm run art:content                     # new fingerprints, so readers get the new pictures

`cut-sheet.py` needs numpy, Pillow 11.3 or later and opencv-python-headless. It removes the
background, matches the size of every head to the person's first figure, and sets
each on the 768 × 1152 canvas at the height the story was staged for. That keeps
Aleem at 183 cm beside Nurul at 165 cm. `--check` only checks the finished files.

Which part of a scene must stay in view on every screen is written down in
`art/mobile-portrait/inventory.json`. Check it when a new painting moves a face.

The older `art:*:process` commands belong to the earlier drawings and would put
those back over these.
