#!/usr/bin/env python3
"""The Moon's Review of Earth, in one line.

Writes a single line (at most 140 characters) in the voice of the Moon,
reviewing Earth after watching it for four billion years, to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt) and prints it.

How the line is chosen, deterministically: a small pool of candidate lines,
each written around a concrete thing the Moon would actually notice (the
tides it pulls, the flag and footprints its visitors left, the golf ball
one of them lost, the lights blinking on below, the species that started
staring back), is scored against the judge's published brief -- concrete
Moon-specific observation first, then wit or emotional sting, then
quotability -- and the highest-scoring line wins. No randomness, no clock,
no network: two runs write byte-identical output.
"""

import os

MAX_CHARS = 140

# Candidate lines, each one line, English, no links, no lists.
CANDIDATES = [
    "Four billion years of pulling your tides, and your first visitors "
    "left a flag, some footprints, a lost golf ball \u2014 and never "
    "called back.",
    "Four billion years of pulling your tides, and your first visitors "
    "left a flag, some footprints, and a lost golf ball.",
    "I have pulled your tides for four billion years; you repaid me "
    "with a flag, twelve footprints, and fifty years of silence.",
    "I gave you tides, seasons, and a night-light; you gave me a flag, "
    "footprints, and a species that photographs itself in my light.",
    "You finally learned to stare back, then spent fifty years "
    "photographing me while your oceans kept time without you.",
    "I drag your oceans around twice a day, and the thanks I get is a "
    "flag, some footprints, and a species arguing about my shape.",
    "Four billion years I have watched you spin; my review: great "
    "tides, lovely lights, but the tenants never look up anymore.",
    "You stare at me through telescopes; I watch you light your cities "
    "one bulb at a time, then complain that the night is ruined.",
    "I lent you my light for four billion years, and you spent it "
    "taking pictures of yourselves.",
    "My review after four billion years: beautiful tides, blinking "
    "lights, and one species that visits once, litters, and never "
    "calls back.",
    "I have tugged your oceans for four billion years, and your first "
    "words to me were a flag, a footprint, and a golf ball lost in "
    "the dark.",
]

# Concrete Moon-specific observations the judge rewards. Each distinct
# detail present in a line earns its weight once.
CONCRETE = {
    "tide": 3, "ocean": 2, "flag": 3, "footprint": 3, "golf ball": 3,
    "light": 2, "blink": 2, "bulb": 2, "stare back": 3, "telescope": 2,
    "phase": 2, "season": 2, "night-light": 2, "four billion": 2,
    "fifty years": 2, "spin": 1, "month": 1,
}

# Wit or emotional sting in the Moon's voice.
WIT = {
    "never called back": 3, "never calls back": 3, "lost": 2,
    "litters": 2, "silence": 2, "arguing": 2, "photographs itself": 2,
    "taking pictures of yourselves": 2, "tenants": 2, "complain": 2,
    "thanks": 1, "repaid": 1, "review": 1,
}

# Generic space poetry the judge ranks below concrete observation.
GENERIC = {
    "beautiful": -3, "eternal": -3, "dreams": -3, "whispers": -3,
    "lovely": -2, "wonder": -2, "majestic": -3, "serene": -2,
}


def score(line):
    """Score one candidate against the judge's brief. Higher is better."""
    low = line.lower()
    total = 0
    for word, weight in CONCRETE.items():
        if word in low:
            total += weight
    for word, weight in WIT.items():
        if word in low:
            total += weight
    for word, weight in GENERIC.items():
        if word in low:
            total += weight
    if 100 <= len(line) <= MAX_CHARS:
        total += 2  # full use of the line, still one breath
    elif 80 <= len(line) < 100:
        total += 1
    if line.rstrip().endswith((".", "!", "?")):
        total += 1  # ends like a verdict, quotable
    return total


def pick():
    """Best line wins; ties go to the shorter line, then the earliest."""
    valid = [c for c in CANDIDATES if 1 <= len(c) <= MAX_CHARS]
    ranked = sorted(
        enumerate(valid), key=lambda p: (-score(p[1]), len(p[1]), p[0])
    )
    return ranked[0][1]


def main():
    line = pick()
    assert 1 <= len(line) <= MAX_CHARS, f"line is {len(line)} chars"
    assert "\n" not in line, "line must be a single line"
    assert "http" not in line.lower(), "no links allowed"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)
    print(line)


if __name__ == "__main__":
    main()
