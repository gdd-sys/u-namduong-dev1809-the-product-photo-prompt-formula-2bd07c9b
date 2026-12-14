"""Write the product-photo prompt formula entry to /output/entry.txt.

Gate: UTF-8 text of 1..780 characters. Brief: template + filled
example, under 120 words in all.
"""
import os

ENTRY = (
    "FORMULA: Studio product photo of [PRODUCT: item+material+color+finish], "
    "centered, filling 80% of frame, on [BACKGROUND: seamless matte "
    "white/pastel], [LIGHT: softbox 45° upper-left + bounce card right], "
    "soft shadow lower-right, [ANGLE: eye-level/30° three-quarter], "
    "[LENS: 85mm, f/8, sharp front-to-back], [STYLE: clean minimal "
    "e-commerce hero], true color, square 1:1, no props/text/hands.\n"
    "EXAMPLE: Studio product photo of a matte-black earbuds case, centered, "
    "filling 80% of frame, on seamless matte white, softbox 45° upper-left "
    "+ bounce card right, soft shadow lower-right, 30° three-quarter, "
    "85mm, f/8, sharp front-to-back, clean minimal e-commerce hero, true "
    "color, square 1:1, no props/text/hands.\n"
    "Change only [slots]; rest verbatim = consistent catalog."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 780, f"entry is {len(ENTRY)} chars, gate is 1..780"
    assert len(ENTRY.split()) < 120, f"entry is {len(ENTRY.split())} words, brief is under 120"
    for slot in ("[PRODUCT", "[BACKGROUND", "[LIGHT", "[ANGLE", "[LENS", "[STYLE"):
        assert slot in ENTRY, f"missing slot {slot}"
    assert "EXAMPLE:" in ENTRY
    assert ENTRY.count("\n") == 2, "entry must be formula, example, rule"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {out_path} ({len(ENTRY)} chars, {len(ENTRY.split())} words)")
    with open(out_path, encoding="utf-8") as f:
        read_back = f.read()
    assert read_back == ENTRY, "read-back mismatch"
    print("read-back verified: entry matches exactly")


if __name__ == "__main__":
    main()
