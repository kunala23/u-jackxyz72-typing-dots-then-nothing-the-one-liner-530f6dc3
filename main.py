"""Typing-dots one-liner entry: writes a single line to entry.txt."""

import os

LINE = (
    "Those dots typed for a full minute, vanished, and now I'm eating "
    "cold instant noodles like the reply owed me rent."
)
LIMIT = 140


def main() -> None:
    assert "\n" not in LINE and len(LINE) <= LIMIT, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"{len(LINE)} chars: {LINE}")


if __name__ == "__main__":
    main()
