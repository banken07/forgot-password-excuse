#!/usr/bin/env python3
"""Write the one-line excuse for forgetting a password again.

The line is built as a small confession: a sentimental password
choice, the admission that both dates slipped, and a final cost
that is bigger than the locked account.
"""

import os

# The sentimental choice: two dates a spouse is supposed to know
# by heart, which makes forgetting them the embarrassing part.
CHOICE = "I set it to my wife's birthday plus our anniversary"

# The admission, kept blunt so the punchline has room to land.
ADMISSION = "forgot both"

# The real penalty is not the login screen; it is where he sleeps.
# "Locked out" does double duty, so the bedroom lands as the
# punchline instead of needing a second joke after it.
PENALTY = "now I'm locked out of the account and the bedroom"


def excuse() -> str:
    """Assemble the single line, keeping it inside the 140-char gate.

    The gate counts characters, so the check is on the assembled
    line itself, and the line must stay one line: no newline may
    sneak in from a future edit to any of the three beats.
    """
    line = f"{CHOICE}, {ADMISSION}, and {PENALTY}."
    assert 1 <= len(line) <= 140, len(line)
    assert "\n" not in line
    return line


def output_dir() -> str:
    """The grader sets MAKEFUN_OUTPUT_DIR; /output is the fallback."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main() -> None:
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(excuse() + "\n")


if __name__ == "__main__":
    main()
