"""Build the picture of Faris talking to Hana from the painted sheets and the courtyard.

It stands in until the scene itself is painted (art/portraits/prompts/cg-faris-wingman.txt),
because the old one showed Faris looking just like Aleem.

    python3 scripts/compose-wingman.py
"""
from __future__ import annotations

import importlib.util
from pathlib import Path

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
ART = ROOT / "public/assets/art"
spec = importlib.util.spec_from_file_location("cut_sheet", ROOT / "scripts/cut-sheet.py")
cut = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cut)


def person(sheet: str, count: int, index: int, height: float, flip: bool = False) -> Image.Image:
    rgba = cut.matte(np.asarray(Image.open(ROOT / f"art/portraits/sheets/{sheet}.avif").convert("RGB")))
    image = Image.fromarray(cut.figures(rgba, count, sheet)[index], "RGBA").convert("RGBa")
    image = image.resize((round(image.width * height / image.height), round(height)), Image.Resampling.LANCZOS).convert("RGBA")
    return image.transpose(Image.Transpose.FLIP_LEFT_RIGHT) if flip else image


def light(image: Image.Image, brightness: float, blur: float = 0) -> Image.Image:
    alpha = image.getchannel("A")
    rgb = ImageEnhance.Brightness(image.convert("RGB")).enhance(brightness)
    # Green light bounces up from the garden, and each figure darkens a little towards the ground.
    ramp = Image.linear_gradient("L").resize(image.size)
    rgb = Image.composite(ImageChops.multiply(rgb, Image.new("RGB", image.size, (196, 200, 196))), rgb, ramp)
    out = Image.merge("RGBA", (*rgb.split(), alpha))
    return out.filter(ImageFilter.GaussianBlur(blur)) if blur else out


def compose(size: tuple[int, int], crop: tuple[float, float, float], people: list[tuple[Image.Image, int, int]]) -> Image.Image:
    width, height = size
    court = Image.open(ART / "backgrounds/bg-language-courtyard.webp").convert("RGB")
    zoom, left, top = crop
    court = court.resize((round(court.width * zoom), round(court.height * zoom)), Image.Resampling.LANCZOS)
    court = court.crop((round(left * court.width), round(top * court.height), round(left * court.width) + width, round(top * court.height) + height))
    scene = court.filter(ImageFilter.GaussianBlur(2.6)).convert("RGBA")
    for image, centre, y in people:
        shadow = Image.new("RGBA", size, (38, 24, 44, 0))
        shape = Image.new("L", size, 0)
        shape.paste(image.getchannel("A"), (centre - image.width // 2 - 16, y + 14))
        shadow.putalpha(shape.filter(ImageFilter.GaussianBlur(22)).point(lambda value: round(value * 0.34)))
        scene.alpha_composite(shadow)
        layer = Image.new("RGBA", size)
        layer.paste(image, (centre - image.width // 2, y))
        scene.alpha_composite(layer)
    # Late sun falls across from the trees.
    sun = Image.new("RGB", size)
    ImageDraw.Draw(sun).polygon([(width * 0.62, 0), (width, 0), (width * 0.72, height), (width * 0.16, height)], fill=(40, 28, 12))
    lit = ImageChops.screen(scene.convert("RGB"), sun.filter(ImageFilter.GaussianBlur(width * 0.07)))
    glow = lit.point(lambda value: max(0, value - 190) * 3).filter(ImageFilter.GaussianBlur(18))
    return ImageChops.screen(lit, ImageEnhance.Brightness(glow).enhance(0.24))


def main() -> None:
    def boy(scale: float) -> Image.Image:
        return light(person("aleem-sec-1", 3, 2, 1019 * scale), 0.86, 0.7)

    def girl(scale: float) -> Image.Image:
        return light(person("hana-1", 3, 2, 999 * scale), 0.98)

    wide = compose((1600, 900), (1.18, 0.08, 0.04), [
        (boy(0.88), 330, 92), (girl(0.98), 790, 60), (light(person("faris-1", 2, 1, 833, flip=True), 1.02), 1236, 206),
    ])
    wide.save(ART / "cg/cg-faris-wingman.webp", quality=88, method=6)
    # Narrower, so here Faris keeps his hands to himself.
    tall = compose((960, 1200), (1.36, 0.22, 0.01), [
        (boy(0.98), 176, 232), (girl(0.98), 452, 250), (light(person("faris-2", 2, 0, 833, flip=True), 1.02), 758, 396),
    ])
    tall.save(ART / "portrait/cg-faris-wingman.webp", quality=88, method=6)


if __name__ == "__main__":
    main()
