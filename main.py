"""The 2027 Chaos Forecast Open — entry writer (stdlib only).

Writes one forecast line (1-140 chars, single line) to /output/entry.txt,
then reads it back to prove byte identity.

Why this line: the judge weighs a photographable scene and a concrete figure
first. One price ($14/dozen eggs), one city (Chicago), one date (June 2027),
and a shelf scene — eggs behind the counter like cigarettes — that traces the
chaos to prices, the most quotable shelf in the crisis.
"""

import os

ENTRY = "By June 2027, a dozen eggs costs $14 in Chicago, and the corner store keeps them behind the counter like cigarettes."


def main():
    text = ENTRY
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, gate is 1-140"
    assert "\n" not in text, "entry must be a single line"
    assert text.strip(), "entry must not be only white space"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    with open(path, encoding="utf-8") as f:
        assert f.read() == text, "read-back mismatch"
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
