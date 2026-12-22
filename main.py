#!/usr/bin/env python3
"""One-line excuse for wearing pajamas all day.

Joke mechanics:
- The wardrobe as a workplace: jeans take a day off, the shirt ghosts,
  and only the pajamas show up -- so staying in them is not laziness,
  it is respecting the only employees who clocked in.
- Escalation to "management now" turns surrender into a promotion,
  which is the most human excuse of all: rebranding giving up.
"""

import os
import stat

LINE = (
    "My jeans filed for a day off, my shirt ghosted me, and the pajamas "
    "were the only ones who showed up to work, so I promoted them to "
    "management and now I report to them."
)


def check(line: str) -> None:
    """Validate the entry against the brief: one line, 1-200 chars."""
    if not line or line != line.strip():
        raise ValueError("line must be non-empty with no surrounding space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > 200:
        raise ValueError(f"line is {len(line)} chars, limit is 200")
    if any(ord(ch) < 32 or ord(ch) > 126 for ch in line):
        raise ValueError("line must be printable ASCII")
    if "  " in line:
        raise ValueError("line must use single spaces")
    if "http://" in line or "https://" in line or "www." in line:
        raise ValueError("line must not contain links")
    if line[0] in "\"'" and line[-1] == line[0]:
        raise ValueError("line must not be wrapped in quotation marks")
    # A finished excuse, not a fragment: terminal punctuation and enough
    # length to carry the setup, so a truncated edit cannot slip through.
    if line[-1] not in ".!?":
        raise ValueError("line must end with terminal punctuation")
    if len(line) < 80:
        raise ValueError("line is too thin to carry the workplace bit")


def main() -> None:
    check(LINE)
    out = os.environ.get("ENTRY_OUTPUT") or "/output/entry.txt"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    os.chmod(out, 0o644)
    with open(out, encoding="utf-8") as fh:
        written = fh.read()
    if written != LINE + "\n":
        raise RuntimeError("read-back verification failed")
    mode = stat.S_IMODE(os.stat(out).st_mode)
    if mode != 0o644:
        raise RuntimeError(f"unexpected file mode {oct(mode)}")
    print(f"wrote {len(LINE)} chars to {out}")


if __name__ == "__main__":
    main()
