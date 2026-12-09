"""make.fun entry: Famous Last Words Before Prod Breaks."""
import os

LINE = (
    "No need for staging - the diff is only three lines, and two of them "
    "are comments."
)

def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()

# Revision pass: wording tightened after a read-through; the line above is final.
