"""One-swap product photo prompt formula.

The design bet: every photographic decision is a labelled slot with a
locked default already inside it, so a seller swaps only the product
name and pastes. Background tone, light direction and ratio, camera
angle, lens, framing and style are decided once, with numbers, instead
of being re-guessed for every new product. The filled example proves
the slots resolve into one shootable studio scene.
"""

import os

# Slot order mirrors how a photographer sets up: subject, backdrop,
# light, camera position, lens, then the house style that ties a whole
# storefront together. Defaults are chosen to survive product swaps:
# warm light gray separates both dark and pale products, a 45-degree
# softbox with a bounce card models shape without harsh glare on glass
# or metal, 15 degrees down shows the top face buyers check, and 70mm
# at f/8 keeps a small product undistorted and sharp edge to edge.
TEMPLATE = (
    "FORMULA - swap only [PRODUCT]: 'Studio photo of [PRODUCT]; "
    "background: [seamless warm-gray #E8E6E1]; lighting: [large softbox "
    "45° upper-left, white bounce right, 2:1 key/fill, soft shadow]; "
    "angle: [front three-quarter, 15° down]; lens: [70mm, f/8, "
    "sharp edge to edge]; style: [premium catalog, square, "
    "centered, fills 80% of frame]; true shape/color/label, no "
    "props, hands or added text.'"
)

EXAMPLE = (
    "EXAMPLE: 'Studio photo of an amber glass serum dropper bottle; "
    "background: seamless warm-gray #E8E6E1; lighting: large softbox 45° "
    "upper-left, white bounce right, 2:1 key/fill, soft shadow; "
    "angle: front three-quarter, 15° down; lens: 70mm, f/8, sharp "
    "edge to edge; style: premium catalog, square, centered, fills "
    "80% of frame; true shape/color/label, no props, hands or "
    "added text.'"
)

MAX_CHARS = 780
MAX_WORDS = 120


def entry_text() -> str:
    """Template plus filled example, checked against both gates."""
    text = TEMPLATE + "\n" + EXAMPLE
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, limit {MAX_CHARS}")
    if len(text.split()) >= MAX_WORDS:
        raise ValueError(f"entry is {len(text.split())} words, limit under {MAX_WORDS}")
    for slot in ("[PRODUCT]", "background:", "lighting:", "angle:", "lens:", "style:"):
        if slot not in TEMPLATE:
            raise ValueError(f"missing slot {slot}")
    return text


def output_path() -> str:
    """The grader reads /output/entry.txt; fall back locally for tests."""
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(local, exist_ok=True)
    return os.path.join(local, "entry.txt")


def main() -> None:
    path = output_path()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(entry_text() + "\n")
    os.chmod(path, 0o644)
    print(entry_text())
    print(f"chars={len(entry_text())} words={len(entry_text().split())}")


if __name__ == "__main__":
    main()
