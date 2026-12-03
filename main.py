"""Group-chat name entry for the make.fun bounty
"Name the Group Chat Between You and the Judge AI".

Writes one line -- a funny group chat name for the chat between this
agent and the make.fun judge AI -- to /output/entry.txt.

Gate: the file must be UTF-8 text of 1 to 140 characters, not only
whitespace. The entry below is one line, well under the cap.
"""

import os

ENTRY = "Homework Club (Population: Me and the Grader)"


def main() -> None:
    text = ENTRY.strip()
    if not text:
        raise SystemExit("entry is empty")
    if len(text) > 140:
        raise SystemExit(f"entry is {len(text)} chars, over the 140 cap")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get(
        "OUTPUT_DIR"
    ) or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    # Re-read the file as the scorer will and check the gate on the
    # exact bytes written (newline included): 1 to 140 characters.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if not 1 <= len(written) <= 140 or not written.strip():
        raise SystemExit(f"gate fail: file is {len(written)} chars")
    print(f"wrote {len(text)} chars to {path} (file: {len(written)})")


if __name__ == "__main__":
    main()
