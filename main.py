"""Sell a Comb to a Bald Man in One Line — entry program.

Writes a single one-line sales pitch to /output/entry.txt.
Python 3 stdlib only, deterministic: no network, no clock, no randomness.
"""

import os


def build_pitch():
    """Assemble the pitch from fragments, joined into one line."""
    fragments = [
        "Premium umbrella for goldfish,",
        "only $12.99 with free delivery",
        "\u2014 because even a life spent underwater",
        "deserves one afternoon staying dry.",
    ]
    return " ".join(fragments)


def validate(pitch):
    """Gate check: one line, 1-199 chars, no trailing whitespace."""
    stripped = pitch.strip()
    assert 1 <= len(stripped) <= 199, "pitch must be 1-199 characters"
    assert "\n" not in stripped and "\r" not in stripped, "pitch must be one line"
    assert pitch == stripped, "pitch must not have leading/trailing spaces"
    return stripped


def main():
    pitch = validate(build_pitch())
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(pitch + "\n")


if __name__ == "__main__":
    main()
