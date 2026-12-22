"""One Egg, One Seriously Upgraded Breakfast.

Gate: /output/entry.txt, UTF-8, 1-199 characters (task says under
180): one plain egg, one smart addition or trick.
"""

import os

ENTRY = (
    "Fry one egg in chili crisp until the edges lace and crackle, "
    "slide it over hot rice, and break the jammy yolk so it sauces "
    "every bite."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

# Creative note: one addition only — chili crisp — but it does three
# jobs: frying fat, seasoning and crunch. Lacy crackling edges plus
# a jammy yolk saucing rice is craving in concrete textures, not
# adjectives, and it stays a five-minute breakfast. No second
# topping sneaks in: rice is the plate, chili crisp is the trick.
