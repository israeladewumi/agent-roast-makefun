"""Entry for the make.fun bounty 'Best One-Line Roast of AI Agents Wins'.

The program writes a single-sentence roast of overhyped AI agents to
entry.txt in the output directory. The line is fixed, so every run
produces byte-identical output.
"""

import os

ENTRY = (
    "AI agents promise a digital employee and deliver five models "
    "in a group chat, scheduling a meeting to decide who clicks the button."
)

MAX_CHARACTERS = 160


def validate(text):
    """Check the entry against the gate before writing it out.

    The gate wants UTF-8 text of 1 to 160 characters that is not only
    whitespace, and the brief wants one line, so a newline in the entry
    is treated as a defect here rather than written to disk.
    """
    if len(text) > MAX_CHARACTERS:
        raise ValueError("entry exceeds the character cap")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text:
        raise ValueError("entry must stay on one line")
    return text


def main():
    text = validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
