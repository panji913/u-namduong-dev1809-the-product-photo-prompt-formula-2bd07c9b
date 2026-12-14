import os
from pathlib import Path

ENTRY = """FORMULA: Studio e-commerce photo of [PRODUCT: material+colour+detail], centred hero, [ANGLE: 45° three-quarter/straight-on/top-down], [LENS: 85mm, f/8, sharp throughout], [BACKGROUND: seamless matte-white/pastel sweep], [LIGHTING: softbox upper-left + bounce card right, soft contact shadow, no glare], [STYLE: premium catalogue, true colour/shape, crisp detail, square, 80% of frame; no props/text/hands/people/distortion].
EXAMPLE: Studio e-commerce photo of a matte sage speckled ceramic mug, centred hero, 45° three-quarter, 85mm, f/8, sharp throughout, seamless warm-white sweep, softbox upper-left + bounce card right, soft contact shadow, no glare, premium catalogue, true colour/shape, crisp detail, square, 80% of frame; no props/text/hands/people/distortion.
"""


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
