"""Name a Tiny Holiday for Today — make.fun program/v1 entry.

Writes the entry's one holiday line to entry.txt in the output
directory (MAKEFUN_OUTPUT_DIR when set, else /output).
"""

import os

LINE = (
    "Second Mailbox Trip Day: check the mailbox once more today, "
    "just in case a card came, and thank the empty box out loud anyway."
)


def check_gate(text: str) -> None:
    """Fail loudly if the line ever breaks the 1-to-140 gate."""
    if not 1 <= len(text) <= 140 or not text.strip():
        raise ValueError(f"entry text breaks the gate: {len(text)} characters")


def main() -> None:
    check_gate(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(f"wrote {path}: {len(LINE)} characters")


if __name__ == "__main__":
    main()
