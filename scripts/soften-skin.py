"""Bring the skin of the earlier sprites from orange to a natural brown.

The people whose new sheets aren't finished keep their earlier sprites for now.
This moves only strongly orange pixels, which on these sprites are skin. It reads
from git, so running it twice doesn't fade anybody twice.

    python3 scripts/soften-skin.py
"""
from __future__ import annotations

import io
import json
import subprocess
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
ART = "public/assets/art/characters"
BEFORE = "7380f8a"  # The last commit with the untouched sprites.


def soften(rgba: np.ndarray) -> np.ndarray:
    hsv = cv2.cvtColor(rgba[..., :3].astype(np.float32) / 255, cv2.COLOR_RGB2HSV)
    hue, saturation, value = hsv[..., 0], hsv[..., 1], hsv[..., 2]
    # 1 inside the skin's range of colours, easing to 0 around it.
    skin = np.clip((hue - 8) / 8, 0, 1) * np.clip((46 - hue) / 8, 0, 1) * np.clip((saturation - 0.36) / 0.16, 0, 1) * np.clip((value - 0.16) / 0.12, 0, 1)
    skin = cv2.GaussianBlur(skin, (0, 0), 0.8)
    hsv[..., 0] = hue + (22 + (hue - 28) * 0.35 - hue) * skin
    hsv[..., 1] = saturation + (np.minimum(saturation, 0.36 + (saturation - 0.36) * 0.5) - saturation) * skin
    hsv[..., 2] = value * (1 - 0.03 * skin)
    out = rgba.copy()
    out[..., :3] = np.clip(cv2.cvtColor(hsv, cv2.COLOR_HSV2RGB) * 255, 0, 255).round()
    return out


def main() -> None:
    families = json.loads((ROOT / "art/portraits/sheets.json").read_text())["families"]
    painted = {name for name, family in families.items() if all((ROOT / "art/portraits/sheets" / sheet["file"]).exists() for sheet in family["sheets"])}
    count = 0
    for path in sorted((ROOT / ART).glob("*/*.webp")):
        if path.parent.name in painted:
            continue
        original = subprocess.run(["git", "show", f"{BEFORE}:{path.relative_to(ROOT)}"], cwd=ROOT, check=True, capture_output=True).stdout
        with Image.open(io.BytesIO(original)) as image:
            result = soften(np.asarray(image.convert("RGBA")))
        Image.fromarray(result, "RGBA").save(path, quality=90, alpha_quality=95, method=6)
        count += 1
    print(f"{count} sprites; {len(painted)} families already have new paintings")


if __name__ == "__main__":
    main()
