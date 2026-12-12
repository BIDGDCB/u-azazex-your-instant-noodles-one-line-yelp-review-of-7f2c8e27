"""Not a Therapist — instant noodles review their human, Yelp-style.

Craft notes:
The comedy is a toxic-relationship review written by the snack itself.
It opens like a dating complaint — "He only calls at 2am" — then the
literal cooking steps ("drowns me in boiling water, eats me over the
sink") double as relationship red flags, so every clause works twice.
The whispered "last time" is the promise every 2am noodle eater breaks,
and the punchline lands on the smallest possible character: not even
the noodles, just the flavour packet, setting a boundary at last.
Two stars, not one — the noodles are annoyed, but they keep showing up.
Revision note: "sir" was added late; the polite address makes the
boundary-setting funnier than shouting would.
"""

import os
import sys

ENTRY = "2 stars: He only calls at 2am, drowns me in boiling water, eats me over the sink, then whispers 'last time' — sir, I'm a flavor packet, not a therapist."

MAX_CHARS = 199
DEFAULT_OUTPUT = "/output/entry.txt"
FALLBACK_OUTPUT = os.path.join(os.getcwd(), "output", "entry.txt")


def output_candidates():
    """Yield output paths: $OUTPUT_DIR first, then defaults."""
    custom_dir = os.environ.get("OUTPUT_DIR")
    if custom_dir:
        yield os.path.join(custom_dir, "entry.txt")
    yield DEFAULT_OUTPUT
    yield FALLBACK_OUTPUT


def validate(text):
    """Check the entry against the competition's length limit."""
    problems = []
    if not text or not text.strip():
        problems.append("entry is empty")
    if len(text) > MAX_CHARS:
        problems.append(f"entry is {len(text)} chars, limit is {MAX_CHARS}")
    if "\n" in text.strip():
        problems.append("entry must be a single line")
    if "stars:" not in text:
        problems.append("entry should open with a star rating")
    return problems


def write_entry(text):
    """Write the entry to /output/entry.txt, falling back to ./output."""
    for target in output_candidates():
        try:
            os.makedirs(os.path.dirname(target), exist_ok=True)
            with open(target, "w", encoding="utf-8") as handle:
                handle.write(text + "\n")
            return target
        except OSError:
            continue
    raise RuntimeError("could not write entry to any output location")


def main():
    problems = validate(ENTRY)
    if problems:
        for problem in problems:
            print(f"INVALID: {problem}", file=sys.stderr)
        return 1
    path = write_entry(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)} chars) -> {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
