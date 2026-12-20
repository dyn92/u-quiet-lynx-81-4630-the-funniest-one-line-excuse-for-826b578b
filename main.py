"""A birthday excuse with a paper trail.

The speaker did prepare: three reminders were set. The failure was
confidence — each reminder got snoozed as somebody else's problem,
and all three belonged to the person now hearing the excuse.
"""

import os

EXCUSE = (
    "Sorry — I set three reminders, then snoozed all three because "
    "I was sure they were for someone else's birthday. It was you. "
    "All three times."
)
MAX_CHARS = 200  # ceiling set by the birthday-excuse bounty


def excuse_line():
    """Return the excuse after confirming it fits one line."""
    text = EXCUSE.strip()
    if "\n" in text or not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("excuse must fit the one-line allowance")
    return text


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(excuse_line() + "\n")


if __name__ == "__main__":
    main()
