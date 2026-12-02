#!/usr/bin/env python3
"""Apakah semua air sama? -- one-line answer, written to /output/entry.txt.

Deterministic: no randomness, no network, no clock. The same bytes every run.
"""

ENTRY = "Tidak \u2014 air putih bikin sehat, air laut bikin haus, air mata bikin baper, dan air PDAM bikin dompet kering."

# Gate from the bounty rules: /output/entry.txt must be UTF-8 text of
# 1 to 140 characters, not only white space, a single line.
MIN_CHARS = 1
MAX_CHARS = 140


def validate_entry(text: str) -> None:
    """Raise ValueError unless the text passes every hard gate constraint."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if "Tidak" not in text:
        raise ValueError("entry must answer the question (Tidak = No)")
    if "bikin" not in text:
        raise ValueError("entry must give a reason why waters differ")


def main() -> None:
    import os

    validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    # Re-read and re-check what actually landed on disk.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read().rstrip("\n")
    validate_entry(written)


if __name__ == "__main__":
    main()
