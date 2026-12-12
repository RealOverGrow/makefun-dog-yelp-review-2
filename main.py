#!/usr/bin/env python3
"""Dog Yelp review entry for make.fun.

Writes one line -- a Yelp-style review of living with Dave, told by his
dog -- to /output/entry.txt. The line is a single fixed string: the joke
is baked in, so the program is deterministic and the gate check below
proves the output is valid before anything is written.
"""

# The entry line. Dog's voice, one scene (the vet lie + the hidden
# leash), one punch at the end: the dog is already in the car.
LINE = (
    "One star. Dave promised the vet was just a drive 47 times. "
    "Yesterday he hid my leash in the laundry basket. "
    "I found it in four minutes. "
    "I am writing this from the back seat."
)


# Gate (kit brief, competition.yaml): /output/entry.txt must be UTF-8
# text of 1 to 199 characters, not only white space. Assert it here so
# a bad line fails loudly instead of shipping an unjudged entry.
GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 199
OUTPUT_PATH = "/output/entry.txt"


def main():
    line = LINE.strip()
    assert line, "entry line must not be empty or only whitespace"
    assert GATE_MIN_CHARS <= len(line) <= GATE_MAX_CHARS, (
        f"gate failed: entry is {len(line)} chars, "
        f"must be {GATE_MIN_CHARS}-{GATE_MAX_CHARS}"
    )
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line)
    print(f"wrote {len(line)} chars to {OUTPUT_PATH}")
    print(line)


if __name__ == "__main__":
    main()
