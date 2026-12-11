"""It Works on My Machine — one-line excuse entry.

Revision notes (finisher pass): the excuse text itself is unchanged
(197 characters on a single line, within the 200-character gate).
This pass only names the character budget explicitly and guards the
output length before writing, so a future edit that breaks the gate
fails loudly here instead of silently at grading time.

The program writes the excuse to ``entry.txt`` inside the output
directory (``MAKEFUN_OUTPUT_DIR``, default ``/output``) and echoes
the same line to stdout.
"""

import os

# Gate from the brief: one line, at most 200 characters.
MAX_CHARS = 200
OUTPUT_FILENAME = "entry.txt"

EXCUSE = (
    "It works on my machine because my .env still says STRIPE_MODE=test, "
    "so at 2:47 a.m. my $1 checkout passed; at the 9:00 demo, Priya "
    "watched prod charge her real card $4,999 for a demo hoodie, twice."
)


def check_excuse(text: str) -> str:
    """Return ``text`` unchanged, or raise if it would break the gate."""
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must be exactly one line")
    if not 0 < len(text) <= MAX_CHARS:
        raise ValueError(
            f"excuse is {len(text)} characters; limit is {MAX_CHARS}"
        )
    return text


def main() -> None:
    excuse = check_excuse(EXCUSE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, OUTPUT_FILENAME)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(excuse + "\n")
    print(excuse)


if __name__ == "__main__":
    main()
