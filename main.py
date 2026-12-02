"""Drama Queen Houseplant — make.fun one-liner entry.

Writes a single dramatic, funny line in the voice of a neglected
houseplant to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Python standard library only, deterministic, no network.
"""

import os

LINE = "You watered the cactus once and called it love, while I have been photosynthesizing pure resentment for six weeks."


def validate(line: str) -> None:
    """Enforce the gate: UTF-8, 1-140 characters, exactly one line."""
    if not 1 <= len(line) <= 140:
        raise ValueError(f"line must be 1-140 characters, got {len(line)}")
    if line.strip() == "":
        raise ValueError("line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")


def main() -> None:
    validate(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    # Round-trip check: what was written must be exactly the line.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != LINE + "\n":
        raise ValueError("written entry does not match the line")


if __name__ == "__main__":
    main()
