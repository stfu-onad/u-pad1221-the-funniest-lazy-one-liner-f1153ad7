"""The Funniest Lazy One-Liner: writes one lazy joke to entry.txt."""

import os

SENTENCE = (
    "I moved my charger across the room to make myself get up, "
    "then bought a 10-foot cable and called that personal growth."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
