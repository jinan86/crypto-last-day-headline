#!/usr/bin/env python3
"""make.fun entry: The Headline From Crypto's Last Day.

Writes one newspaper headline from crypto's last day — an obituary
for the whole asset class — to /output/entry.txt. Deterministic,
stdlib only, no network: the headline text is fixed in this file.
"""

import os

HEADLINE = (
    "CRYPTO, 2009\u20132026: Survived by 40,000 Worthless Tokens, "
    "12 Million Bagholders, and One Wallet Whose Password Died With It"
)


def main() -> None:
    text = HEADLINE.strip()
    if not text or text.isspace():
        raise ValueError("headline must not be blank")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"headline length {len(text)} out of range 1-200")
    if "\n" in text or "\r" in text:
        raise ValueError("headline must be a single line")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
