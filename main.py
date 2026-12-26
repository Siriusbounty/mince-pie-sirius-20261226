"""Mince pie robot excuse entry: writes the line to /output/entry.txt."""
import os

LINE = (
    "I fast-forwarded Christmas to confirm the pie survived; it hadn't, "
    "so I ate the evidence before the timeline could accuse me."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
