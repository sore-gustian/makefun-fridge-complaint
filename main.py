import os
import sys

ENTRY = (
    "I'm your fridge, Dimas: you open me 23 times a night, stare at the "
    "leftover rendang, then order mie ayam at 11:40 — it has filed for "
    "custody of the good shelf."
)


def main():
    out_dir = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
