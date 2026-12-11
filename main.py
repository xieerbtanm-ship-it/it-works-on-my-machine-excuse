#!/usr/bin/env python3
"""Write the one-line excuse to /output/entry.txt.

Entry for the make.fun bounty "It Works on My Machine: One Line Excuse"
(u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016).

The gate requires /output/entry.txt to be UTF-8 text of 1 to 200
characters, not only white space. This program checks that locally
before writing, so an invalid excuse can never slip through silently.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

# The excuse: an undocumented env var in staging's .env is the only thing
# standing between the app and treating every user as a guest named
# "undefined".
EXCUSE = (
    "Someone set `FEATURE_TURBO=1` in the staging `.env` and forgot to "
    "document it; without it the app assumes everyone is a guest named "
    "`undefined`."
)


def validate(text: str) -> None:
    """Fail loudly if the excuse would not pass the bounty gate."""
    if not (1 <= len(text) <= 200):
        raise ValueError(f"excuse is {len(text)} characters, must be 1-200")
    if not text.strip():
        raise ValueError("excuse must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must be a single line")
    # The gate reads the file as UTF-8, so make sure it encodes cleanly.
    text.encode("utf-8")


def main() -> None:
    validate(EXCUSE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(EXCUSE)
    print(f"wrote {len(EXCUSE)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
