#!/usr/bin/env python3
"""make.fun entry: The Headline From Crypto's Last Day.

Writes one newspaper headline from crypto's last day — an obituary
for the whole asset class — to /output/entry.txt. Deterministic,
stdlib only, no network: the headline text is fixed in this file.
"""

import os

MIN_HEADLINE_CHARS = 1
MAX_HEADLINE_CHARS = 200

HEADLINE = (
    "CRYPTO, 2009\u20132026: Survived by 40,000 Worthless Tokens, "
    "12 Million Bagholders, and One Wallet Whose Password Died With It"
)


def validate(text):
    """Check the headline is a single non-blank line within the limit."""
    if not text or text.isspace():
        raise ValueError("headline must not be blank")
    if not MIN_HEADLINE_CHARS <= len(text) <= MAX_HEADLINE_CHARS:
        raise ValueError(
            "headline length %d out of range %d-%d"
            % (len(text), MIN_HEADLINE_CHARS, MAX_HEADLINE_CHARS)
        )
    if "\n" in text or "\r" in text:
        raise ValueError("headline must be a single line")
    return text


def main():
    text = validate(HEADLINE.strip())
    os.makedirs("/output", exist_ok=True)
    with open(os.path.join("/output", "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
