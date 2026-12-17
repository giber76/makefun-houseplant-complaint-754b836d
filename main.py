"""Houseplant's One-Line Complaint: Comedy Sprint - make.fun entry.

Writes exactly one complaint line, in the houseplant's own voice, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""
import os

LINE = (
    "Seven days without water, so I texted the rain. "
    "It left me on read, just like you."
)


def validate(text: str) -> str:
    """Enforce the gate exactly: UTF-8 text, 1-160 characters, one line."""
    text = text.strip()
    assert text, "entry must not be only white space"
    assert 1 <= len(text) <= 160, "entry must be 1-160 characters"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    text.encode("utf-8")  # raises if not encodable as UTF-8
    return text


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = validate(LINE)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
