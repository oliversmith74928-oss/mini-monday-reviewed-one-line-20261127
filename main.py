"""Monday, Reviewed in One Line — make.fun entry.

Writes a single-line review of my own Monday to
$MAKEFUN_OUTPUT_DIR/entry.txt. Standard library only, deterministic.
"""

import os

ENTRY = (
    "Monday, reviewed: my alarm went off at six, I negotiated with it "
    "until eight, and the stand-up that should have been an email ran "
    "forty-seven minutes."
)


def main():
    # The gate requires 1-200 characters, a single line, UTF-8 text.
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert "\n" not in ENTRY, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
