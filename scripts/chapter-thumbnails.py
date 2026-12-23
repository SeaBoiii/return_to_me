"""Crop one small picture for each chapter card from the deployed artwork.

Run it again whenever one of the source paintings changes:
    python3 scripts/chapter-thumbnails.py
"""
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
ART = ROOT / "public/assets/art"
OUT = ROOT / "src/assets/chapters"
SIZE = (480, 270)

# chapter id: (painting, horizontal centre, vertical centre, share of the width kept)
CROPS = {
    "prologue": ("backgrounds/bg-dawn-window", 0.62, 0.42, 0.72),
    "chapter-1": ("cg/cg-graduation-promise", 0.5, 0.45, 0.68),
    "chapter-2": ("cg/cg-faris-wingman", 0.52, 0.42, 0.74),
    "chapter-3": ("cg/cg-shared-earpiece", 0.62, 0.45, 0.8),
    "chapter-4": ("backgrounds/bg-jc-study-area", 0.5, 0.5, 0.85),
    "chapter-5": ("cg/cg-zoo-distance", 0.5, 0.45, 0.86),
    "chapter-ns": ("cg/cg-raya-first-sight", 0.5, 0.45, 0.88),
    "chapter-6": ("cg/cg-uss-confession", 0.5, 0.4, 0.66),
    "chapter-7": ("backgrounds/bg-office-pantry", 0.5, 0.5, 0.9),
    "chapter-8": ("backgrounds/bg-airport-departure", 0.5, 0.5, 0.9),
    "chapter-9": ("cg/cg-umrah-jabal-nur", 0.5, 0.45, 0.86),
    "chapter-10": ("cg/cg-nabawi-release", 0.5, 0.48, 0.86),
    "chapter-11": ("cg/cg-kallang-confession", 0.5, 0.42, 0.8),
    "epilogue": ("cg/cg-wedding-planning", 0.48, 0.42, 0.84),
}


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for chapter, (source, x, y, share) in CROPS.items():
        with Image.open(ART / f"{source}.webp") as picture:
            picture = picture.convert("RGB")
            width = picture.width * share
            height = width * SIZE[1] / SIZE[0]
            left = min(max(0, picture.width * x - width / 2), picture.width - width)
            top = min(max(0, picture.height * y - height / 2), picture.height - height)
            box = (round(left), round(top), round(left + width), round(top + height))
            picture.crop(box).resize(SIZE, Image.Resampling.LANCZOS).save(OUT / f"{chapter}.webp", quality=78, method=6)
    print(f"{len(CROPS)} chapter pictures, {sum(p.stat().st_size for p in OUT.glob('*.webp')) // 1024} KB")


if __name__ == "__main__":
    main()
