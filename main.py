import os

ENTRY = (
    "FORMULA (swap [PRODUCT] only): Studio e-commerce photo of "
    "[PRODUCT: color+material+item+key detail], centered, 80% of frame, "
    "[ANGLE: three-quarter eye-level], on [BACKGROUND: seamless white "
    "sweep], [LIGHTING: big softbox upper-left, fill card right, soft "
    "shadow], [LENS: 85mm, f/8, deep focus], [STYLE: square 1:1, minimal "
    "premium catalog, true color, crisp edges]; no hands, props, clutter, "
    "fake text/logos, warping.\n"
    "EXAMPLE: Studio e-commerce photo of a matte sage stoneware mug, handle right, "
    "centered, 80% of frame, three-quarter eye-level, on seamless white "
    "sweep, big softbox upper-left, fill card right, soft shadow, 85mm, "
    "f/8, deep focus, square 1:1, minimal premium catalog, true color, "
    "crisp edges; no hands, props, clutter, fake text/logos, warping."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
