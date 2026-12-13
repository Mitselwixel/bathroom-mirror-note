"""Write one bathroom-mirror note to the entry output file.

The note is a single line, well inside the 140-character gate: a running
tally of shower concerts, the neighbors' encore request, and the earplugs.
"""

import os

NOTE = (
    "Day 214 of your shower concerts. The neighbors requested an encore "
    "\u2014 and earplugs. Love you. Mostly earplugs."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(NOTE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
