"""It Works on My Machine: One Line Excuse.

Writes the one-line excuse (197 characters, one line) to
/output/entry.txt for the grader.
"""

import os

EXCUSE = (
    "It works on my machine because my .env still says STRIPE_MODE=test, "
    "so at 2:47 a.m. my $1 checkout passed; at the 9:00 demo, Priya "
    "watched prod charge her real card $4,999 for a demo hoodie, twice."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")
    print(EXCUSE)


if __name__ == "__main__":
    main()
