"""Teamwork, Served in a Thimble — make.fun entry.

Writes exactly one passive-aggressive line to entry.txt in
$MAKEFUN_OUTPUT_DIR (falling back to /output, output/, then ./).
"""

import os

LINE = (
    "To whoever left two drops: I served them in a thimble at the "
    "9 a.m. meeting as your contribution to teamwork."
)


def candidate_paths():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        yield os.path.join(out_dir, "entry.txt")
    yield "/output/entry.txt"
    yield os.path.join("output", "entry.txt")
    yield "entry.txt"


def main():
    last_error = None
    for path in candidate_paths():
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(LINE + "\n")
            return
        except OSError as exc:  # unwritable fallback: try the next one
            last_error = exc
    raise last_error


if __name__ == "__main__":
    main()
