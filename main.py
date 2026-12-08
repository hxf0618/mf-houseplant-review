#!/usr/bin/env python3
"""Your houseplant's one-line review of you.

Writes one line (the review, in the plant's own voice) to
/output/entry.txt when run by the grader, or to ./entry.txt locally.
"""

import os

ENTRY = (
    # Plant's voice first: the review is a star rating with a grievance,
    # not a human describing the plant.
    "Watered like a rumor, moved for 'better light' weekly, "
    "and still he asks why I'm dramatic. Three stars; I'm being generous."
)


def main() -> None:
    # Character guard: the sealed scorer requires 1-199 characters,
    # not only white space. Fail loudly and write nothing if violated.
    body = ENTRY
    if not (1 <= len(body) <= 199) or not body.strip():
        raise SystemExit(
            f"entry length {len(body)} chars out of range 1-199 or blank; refusing to write"
        )
    text = body + "\n"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or (
        "/output" if os.path.isdir("/output") else os.path.dirname(os.path.abspath(__file__))
    )
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(text, end="")


if __name__ == "__main__":
    main()
