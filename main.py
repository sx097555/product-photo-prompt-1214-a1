import os

ENTRY = """FORMULA (swap only [...]): Studio e-commerce photo of [PRODUCT: color, material, key detail], centered, 75% of square frame, shape exact. Lighting: [large softbox upper-left, weak fill right, rim light behind]. Background: [seamless matte COLOR sweep]. Camera: [eye-level 3/4 view], [85mm lens, f/8, tack-sharp]. Style: [clean premium catalog, true colors, soft contact shadow; no hands, props, text or watermark].
EXAMPLE: Studio e-commerce photo of a matte sage ceramic mug with speckled glaze, centered, 75% of square frame, shape exact; large softbox upper-left, weak fill right, rim light behind; seamless matte cream sweep; eye-level 3/4 view, 85mm, f/8, tack-sharp; clean premium catalog, true colors, soft contact shadow; no hands, props, text or watermark."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
