"""Quantum One-Liner Sprint v3.

Writes a single quantum one-liner to /output/entry.txt.
Standard library only. No network, no dynamic code.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

# The entry line, assembled from its three beats so each beat stays
# individually readable: premise, escalation, concrete closing image.
PREMISE = "I entangled my transmon qubit with the office coffee machine,"
ESCALATION = "and now the break room is a superposition of decaf and a small fire,"
CLOSING_IMAGE = "so I'm staring at a curling black receipt."


def build_entry() -> str:
    """Join the three beats into the single entry line."""
    return " ".join((PREMISE, ESCALATION, CLOSING_IMAGE))


def write_entry(path: str, text: str) -> None:
    """Write the entry line to path, creating its directory if needed."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)


def main() -> None:
    write_entry(OUTPUT_PATH, build_entry())


if __name__ == "__main__":
    main()
