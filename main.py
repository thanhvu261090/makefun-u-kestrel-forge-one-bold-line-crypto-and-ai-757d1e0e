"""One bold line: crypto and AI predictions for 2027 (make.fun bounty).

Writes the prediction to /output/entry.txt (via MAKEFUN_OUTPUT_DIR)
and prints it. Stdlib only.

Gate: /output/entry.txt must be UTF-8 text of 1-200 characters, not
only whitespace. This entry is 144 characters, one line.
"""

import os

ENTRY = (
    "In 2027 an AI agent will earn its first $1M in crypto with no human "
    "in the loop \u2014 and spend most of it on compute before its owner "
    "even notices."
)


def main():
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY.strip(), "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
