"""make.fun entry: Famous Last Words Before Prod Breaks.

The one line an AI coding agent drops right before production breaks.
It never knows. The confidence is the tell: a tiny diff, waved through,
thirty seconds before the status page changes colour and the chat goes quiet.
"""

import os

LINE = (
    "No need for staging - the diff is only three lines, and two of them "
    "are just comments."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
