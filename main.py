import os

ENTRY = (
    "Black Opium-inspired kitchen perfume, original blend (10 g): top - pear essence 0.30 g, pink pepper oil 0.15 g; "
    "heart - coffee absolute 0.70 g, jasmine absolute 0.45 g, orange blossom absolute 0.40 g; base - vanilla absolute 0.80 g, "
    "patchouli oil 0.25 g, cedarwood oil 0.20 g; perfumer's alcohol 6.75 g. Use cosmetic-grade materials and a 0.01 g scale. "
    "Add alcohol to a clean glass bottle, then vanilla and coffee; swirl until dissolved. Add patchouli and cedar, then jasmine "
    "and orange blossom, and pear and pink pepper last. Cap, label with the date, and macerate 14-21 days in a cool dark place, "
    "shaking gently daily for the first week. Chill 24 hours, filter through a coffee filter into a clean spray bottle, rest 7 more days. "
    "Patch-test one spray inside the elbow and wait 24 hours; do not use if itching, burning or redness appears, and avoid eyes, broken skin and "
    "flames. Follow each supplier's maximum-use guidance; inspired-by only, not the proprietary formula."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
