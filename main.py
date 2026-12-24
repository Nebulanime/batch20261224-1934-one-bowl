import os

ENTRY = (
    "3-min tuna crunch: mash a can of tuna with 100g Greek yogurt, lemon, "
    "mustard, pickle & cucumber; top chili crisp, crushed crackers"
    "—creamy, tangy, fiery, crunchy, ~40g protein."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
