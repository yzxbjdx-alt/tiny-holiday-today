"""Entry for the make.fun contest "Name a Tiny Holiday for Today".

The whole program does one small, deliberate thing: it records the
submitted one-line holiday in /output/entry.txt and echoes it to
standard output so a human running it locally can see exactly what
was entered.
"""

import os

ENTRY = (
    "Unsent Text Amnesty: delete the draft you've feared since March, "
    "then send that person two words: 'thinking of you.'"
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def write_entry(text: str, path: str = OUTPUT_PATH) -> str:
    """Write the entry text to disk, creating the directory if needed."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    return path


def main() -> None:
    # Write first, then echo: if the write ever fails, nothing is
    # printed, so a clean run always means the file on disk and the
    # line on screen agree with each other.
    write_entry(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
