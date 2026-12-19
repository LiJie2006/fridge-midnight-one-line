"""One-line entry: The Fridge at Midnight (make.fun)."""

import os

LINE = "At midnight the fridge doesn't open for food — it opens for a negotiation: leftover pizza in exchange for my dignity."


def main():
    print(LINE)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    main()
