"""Cut painted expression sheets into the game's sprites.

A sheet is one painting of the same person two or three times in a row, on flat
magenta or green, cut off at the knees by the bottom edge. The jobs are listed in
art/portraits/sheets.json. For each one this script:

1. removes the background and the colour it throws on the edges;
2. separates the figures, left to right;
3. compares every face with the family's first figure, so that a head is the same
   size in every expression even when the painter's framing drifted;
4. sets the figure on the 768 x 1152 canvas at the height the story expects.

    python3 scripts/cut-sheet.py            every sheet
    python3 scripts/cut-sheet.py faris      one family
    python3 scripts/cut-sheet.py --check    only check the deployed sprites

The sheets are AVIF with full-resolution colour: WebP halves it, which leaves a pink or
green line around hair. Needs numpy, opencv-python-headless and Pillow 11.3 or later.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
PORTRAITS = ROOT / "art/portraits"
OUT = ROOT / "public/assets/art/characters"
CANVAS = (768, 1152)
BASELINE = 1149


def matte(rgb: np.ndarray) -> np.ndarray:
    """Return RGBA with the key colour measured from the border and removed."""
    pixels = rgb.astype(np.float32)
    border = np.concatenate([pixels[:12].reshape(-1, 3), pixels[:, :12].reshape(-1, 3), pixels[:, -12:].reshape(-1, 3)])
    key = np.median(border, axis=0)
    green = key[1] > (key[0] + key[2]) / 2
    # How much stronger the key's own channels are than the rest, as a share of the key itself.
    if green:
        excess = pixels[..., 1] - np.maximum(pixels[..., 0], pixels[..., 2])
        full = key[1] - max(key[0], key[2])
    else:
        excess = np.minimum(pixels[..., 0], pixels[..., 2]) - pixels[..., 1]
        full = min(key[0], key[2]) - key[1]
    share = np.clip(excess / full, 0, 1)
    distance = np.linalg.norm(pixels - key, axis=2) / 255
    # Only what is joined to the border, or is unmistakably the key, is background.
    sure = (share > 0.72) & (distance < 0.55)
    alpha = np.clip(1 - (share - 0.12) / 0.6, 0, 1)
    near = cv2.dilate(sure.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9))) > 0
    alpha = np.where(near, alpha, 1.0)
    alpha[sure] = 0
    # Take the key back out of half-covered pixels, then cap whatever cast is left at the edge.
    cover = np.maximum(alpha, 0.05)[..., None]
    clean = np.where((alpha > 0)[..., None] & (alpha < 1)[..., None], (pixels - key * (1 - cover)) / cover, pixels)
    # The key also throws light onto the paint near the edge. Nobody on a green sheet wears green and nobody on a
    # magenta one wears pink, so whatever still leans that way is mixed-in key: work out how much, and unmix it.
    inside = cv2.distanceTransform((alpha > 0.98).astype(np.uint8), cv2.DIST_L2, 5)
    allowed = np.clip(inside / 14, 0, 1) * 18
    if green:
        lean = clean[..., 1] - np.maximum(clean[..., 0], clean[..., 2])
    else:
        # Brown hair and skin have less blue than green, the more so the redder they are.
        redness = np.clip((clean[..., 0] - clean[..., 1]) / np.maximum(clean[..., 0], 1), 0, 0.5)
        edge = 1 - np.clip(inside / 14, 0, 1)
        lean = np.minimum(clean[..., 0], clean[..., 2]) - clean[..., 1] * (1 - 0.6 * redness * edge) + 5 * edge
    spill = np.clip((lean - allowed) / 255, 0, 0.8)[..., None]
    clean = (clean - spill * np.array([0, 255, 0] if green else [255, 0, 255])) / (1 - spill)
    # Near the edge, nothing may lean further towards green than the paint just inside it does, so a yellow shirt or a teal
    # tie keeps its colour. Green light on skin turns yellow, which the step above can't see; and taking magenta out of
    # black hair can leave it green.
    clean = np.clip(clean, 0, 255)
    lean = clean[..., 1] - (clean[..., 0] + clean[..., 2]) / 2
    deep = (inside > 7).astype(np.float32)
    weight = cv2.GaussianBlur(deep, (0, 0), 7)
    usual = np.where(weight > 1e-3, cv2.GaussianBlur((lean * deep).astype(np.float32), (0, 0), 7) / np.maximum(weight, 1e-3), 0)
    usual = np.clip(usual, -0.06 * clean.max(axis=2) if green else 0, 40)  # dark hair and glasses beside skin stay neutral
    extra = np.maximum(lean - usual, 0) * np.clip((9 - inside) / 4, 0, 1)
    if green:
        spill = np.clip(extra / 255, 0, 0.6)[..., None]
        clean = (clean - spill * np.array([0, 255, 0])) / (1 - spill)
    else:
        clean[..., 1] -= extra
    if not green:
        # Black hair and charcoal cloth come back from a magenta sheet slightly purple, from a green one not at all.
        # Take most of it out of the darks, so that hair doesn't change colour when the clothes do.
        purple = np.clip(np.minimum(clean[..., 0], clean[..., 2]) - clean[..., 1] - 2, 0, None)
        dark = np.clip((110 - clean.max(axis=2)) / 40, 0, 1)
        clean = clean - (purple * dark * 0.75)[..., None] * np.array([1, 0, 0.8])
    # The plum shadows make white shirts look lavender beside warm skin. Bring only the near-whites back. Cream and
    # skin have less blue than green. That is judged over the whole patch of cloth, or the folds turn blotchy.
    clean = np.clip(clean, 0, 255)
    low, high = clean.min(axis=2), clean.max(axis=2)
    white = np.clip((low - 110) / 50, 0, 1) * np.clip((0.30 - (high - low) / np.maximum(high, 1)) / 0.10, 0, 1) * (alpha > 0)
    lilac = np.clip((clean[..., 2] - clean[..., 1] + 6) / 6, 0, 1)
    white, lilac = white.astype(np.float32), lilac.astype(np.float32)
    lilac = cv2.GaussianBlur(lilac * white, (0, 0), 16) / np.maximum(cv2.GaussianBlur(white, (0, 0), 16), 1e-3)
    mix = (white * np.clip(lilac * 1.4 - 0.2, 0, 1) * 0.8)[..., None]
    light = clean.mean(axis=2, keepdims=True) * 1.03
    clean = clean * (1 - mix) + light * np.array([1.012, 1.0, 0.985]) * mix
    return np.dstack([np.clip(clean, 0, 255), alpha * 255]).astype(np.uint8)


def figures(rgba: np.ndarray, count: int, source: str) -> list[np.ndarray]:
    """The largest pieces, left to right, each without its neighbours."""
    solid = (rgba[..., 3] > 90).astype(np.uint8)
    total, labels, stats, _ = cv2.connectedComponentsWithStats(solid, connectivity=8)
    order = sorted(range(1, total), key=lambda i: -stats[i, cv2.CC_STAT_AREA])[:count]
    if len(order) < count or stats[order[-1], cv2.CC_STAT_AREA] < 0.35 * stats[order[0], cv2.CC_STAT_AREA]:
        raise ValueError(f"{source}: found {len(order)} clear figures, expected {count}")
    cut = []
    for index in sorted(order, key=lambda i: stats[i, cv2.CC_STAT_LEFT]):
        mask = cv2.dilate((labels == index).astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
        piece = rgba.copy()
        piece[..., 3] = np.where(mask, piece[..., 3], 0)
        ys, xs = np.where(piece[..., 3] > 16)
        cut.append(piece[ys.min():ys.max() + 1, xs.min():xs.max() + 1])
    return cut


def head(figure: np.ndarray, share: float) -> np.ndarray:
    flat = figure[: round(figure.shape[0] * share)].astype(np.float32)
    alpha = flat[..., 3:] / 255
    return cv2.cvtColor((flat[..., :3] * alpha + 128 * (1 - alpha)).astype(np.uint8), cv2.COLOR_RGB2GRAY)


def relative_scale(anchor: np.ndarray, figure: np.ndarray) -> float:
    """How much to resize a figure so that its head matches the anchor's."""
    template = head(anchor, 0.27)
    ys = np.where(anchor[: template.shape[0], :, 3] > 90)
    left, right = ys[1].min(), ys[1].max()
    middle, half = (left + right) // 2, round(template.shape[0] * 0.36)
    template = template[round(template.shape[0] * 0.12):, max(0, middle - half): middle + half]
    best = (-1.0, 1.0)
    picture = head(figure, 0.42)
    for scale in np.arange(0.78, 1.29, 0.01):
        resized = cv2.resize(picture, None, fx=scale, fy=scale, interpolation=cv2.INTER_AREA)
        resized = cv2.copyMakeBorder(resized, 20, 20, 60, 60, cv2.BORDER_CONSTANT, value=128)
        if resized.shape[0] < template.shape[0] or resized.shape[1] < template.shape[1]:
            continue
        score = float(cv2.matchTemplate(resized, template, cv2.TM_CCOEFF_NORMED).max())
        best = max(best, (score, float(scale)))
    return best[1]


def place(figure: np.ndarray, scale: float, height: int) -> Image.Image:
    image = Image.fromarray(figure, "RGBA").convert("RGBa")
    image = image.resize((round(image.width * scale), max(height, round(image.height * scale))), Image.Resampling.LANCZOS)
    image = image.crop((0, 0, image.width, height)).convert("RGBA")
    if image.width > CANVAS[0] - 8:
        raise ValueError(f"{image.width}px wide: too wide for the canvas")
    canvas = Image.new("RGBA", CANVAS)
    # Centre on the head and shoulders, so a raised hand doesn't push the person aside.
    alpha = np.asarray(image)[: round(height * 0.5), :, 3]
    xs = np.where(alpha[: round(height * 0.16)] > 60)[1]
    middle = (int(np.percentile(xs, 2)) + int(np.percentile(xs, 98))) / 2
    left = min(max(4, round(CANVAS[0] / 2 - middle)), CANVAS[0] - 4 - image.width)
    canvas.alpha_composite(image, (left, BASELINE - height))
    return canvas


def cut_family(name: str, family: dict) -> None:
    people: list[tuple[str, np.ndarray]] = []
    for sheet in family["sheets"]:
        source = PORTRAITS / "sheets" / sheet["file"]
        rgba = matte(np.asarray(Image.open(source).convert("RGB")))
        people += zip(sheet["expressions"], figures(rgba, len(sheet["expressions"]), sheet["file"]), strict=True)
    if family.get("full"):  # Seen down to their shoes: nothing may be cropped, so each simply fills the height.
        scales = [family["height"] / figure.shape[0] for _, figure in people]
    else:
        # Same head size for all. The shortest cut sets the scale, and the others lose a little trouser.
        matches = [1.0, *(relative_scale(people[0][1], figure) for _, figure in people[1:])]
        base = max(family["height"] / (figure.shape[0] * match) for (_, figure), match in zip(people, matches, strict=True))
        scales = [base * match for match in matches]
    for (expression, figure), scale in zip(people, scales, strict=True):
        target = OUT / name / f"{expression}.webp"
        target.parent.mkdir(parents=True, exist_ok=True)
        place(figure, scale, family["height"]).save(target, quality=90, alpha_quality=95, method=6)
        print(f"  {name}/{expression}: x{scale:.2f}, {target.stat().st_size // 1024} KB")


def check(families: dict) -> None:
    for name, family in families.items():
        for sheet in family["sheets"]:
            for expression in sheet["expressions"]:
                path = OUT / name / f"{expression}.webp"
                with Image.open(path) as image:
                    box = image.getchannel("A").point(lambda value: 255 if value >= 16 else 0).getbbox()
                    if image.size != CANVAS or box is None or box[3] != BASELINE or abs(box[3] - box[1] - family["height"]) > 3:
                        raise ValueError(f"{path}: {image.size}, {box}; expected height {family['height']}")
    print("Every sprite has the right canvas, height and baseline.")


def main() -> None:
    families = json.loads((PORTRAITS / "sheets.json").read_text())["families"]
    wanted = [argument for argument in sys.argv[1:] if not argument.startswith("--")]
    chosen = {name: families[name] for name in wanted} if wanted else families
    if "--check" not in sys.argv:
        for name, family in chosen.items():
            cut_family(name, family)
    check(chosen)


if __name__ == "__main__":
    main()
