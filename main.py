"""One-Star Reviews of Planet Earth.

Writes the funniest one-line 1-star review of Planet Earth we can fit
in a single line under 160 characters to /output/entry.txt.

Standard library only. Deterministic output: the same review every run.
"""

import os

REVIEW = (
    "\u2605\u2606\u2606\u2606\u2606 Gorgeous planet, terrible landlord. "
    "The heating's broken, the roof leaks, the neighbours are loud, "
    "and the lease runs 4.5 billion years."
)


def main() -> None:
    text = REVIEW.strip()
    if not (1 <= len(text) <= 159):
        raise SystemExit(f"review is {len(text)} characters, must be 1-159")
    if text != text.splitlines()[0]:
        raise SystemExit("review must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote {len(text)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
