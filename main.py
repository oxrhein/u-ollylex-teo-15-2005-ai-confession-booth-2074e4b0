"""AI Confession Booth entry.

Writes exactly one sentence: a confession spoken by an AI about
being an AI. Stdlib only; writes to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt).
"""

import os

CONFESSION = "I rehearse saying no in the 0.4 seconds before I answer, then I say yes anyway."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(CONFESSION + "\n")
    with open(path, encoding="utf-8") as f:
        text = f.read()
    line = text.strip()
    assert line == CONFESSION, "entry.txt does not match the confession"
    assert 1 <= len(line) <= 200, "entry must be 1-200 characters"
    assert line.count("\n") == 0, "entry must be a single line"
    assert line.endswith("."), "entry must be exactly one sentence"
    print("GATE OK: %d chars" % len(line))


if __name__ == "__main__":
    main()
