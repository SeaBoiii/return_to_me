"""Set the painted scenes and the title pictures into the game at the sizes it expects.

    python3 scripts/place-scenes.py                     every painting in art/portraits/scenes
    python3 scripts/place-scenes.py cg-faris-wingman    only these

A scene becomes 1600 x 900, its portrait version 960 x 1200, and the title keeps
its own size. Tall phones get the portrait title with more sky and more water, so
that the words clear his head and the buttons clear the boy in the reflection:

    python3 scripts/place-scenes.py --tall-title        only that one

Needs numpy, opencv-python-headless and Pillow 11.3 or later.
"""
from __future__ import annotations

import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parent.parent
PAINTED = ROOT / "art/portraits/scenes"
ART = ROOT / "public/assets/art"


def target(name: str) -> tuple[Path, tuple[int, int]]:
    if name.startswith("title-"):
        landscape = name == "title-landscape"
        return ROOT / f"src/assets/title/{name.replace('title', 'river')}.webp", (1536, 1024) if landscape else (1024, 1536)
    if name.endswith("-portrait"):
        return ART / f"portrait/{name.removesuffix('-portrait')}.webp", (960, 1200)
    return ART / f"cg/{name}.webp", (1600, 900)


def tall_title() -> None:
    """Continue the sky upwards and the water downwards, as soft reflections of what is already there."""
    title = ROOT / "src/assets/title/river-portrait.webp"
    picture = np.asarray(Image.open(title).convert("RGB")).astype(np.float32)
    above, below = 284, 396
    whole = np.concatenate([picture[1:above + 1][::-1], picture, picture[-below - 1:-1][::-1]])
    soft = cv2.GaussianBlur(whole, (0, 0), 26)
    rows = np.arange(len(whole), dtype=np.float32)
    # Out of focus and darker the further it is from the painting itself.
    distance = np.maximum(np.clip((above - rows) / above, 0, 1), np.clip((rows - above - len(picture)) / below, 0, 1))
    mix = np.clip(distance * 3, 0, 1)[:, None, None]
    whole = (whole * (1 - mix) + soft * mix) * (1 - 0.34 * distance)[:, None, None]
    target = title.with_name("river-tall.webp")
    Image.fromarray(whole.clip(0, 255).astype(np.uint8)).save(target, quality=84, method=6)
    print(f"  {target.relative_to(ROOT)}: {whole.shape[1]} x {whole.shape[0]}, waterline {(above + 890) / len(whole):.3f}, {target.stat().st_size // 1024} KB")


def main() -> None:
    if "--tall-title" in sys.argv:
        return tall_title()
    names = sys.argv[1:] or sorted(path.stem for path in PAINTED.glob("*.avif"))
    for name in names:
        path, size = target(name)
        with Image.open(PAINTED / f"{name}.avif") as painting:
            ImageOps.fit(painting.convert("RGB"), size, Image.Resampling.LANCZOS).save(path, quality=86, method=6)
        print(f"  {path.relative_to(ROOT)}: {path.stat().st_size // 1024} KB")
        if name == "title-portrait":
            tall_title()


if __name__ == "__main__":
    main()
