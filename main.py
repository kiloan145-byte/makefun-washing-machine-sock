"""The Funniest One-Line Excuse Your Washing Machine Gave for Eating One Sock.

Writes one first-person excuse (160 characters or fewer) to
$MAKEFUN_OUTPUT_DIR/entry.txt, defaulting to /output/entry.txt.
Standard library only.
"""

import os

TEXT = (
    "For 214 loads you've fed me coins, tissues and one underwire bra, "
    "and never once cleaned my filter. The left sock stays in the pump. "
    "Consider it back pay."
)


def validate_entry(text):
    """Enforce the bounty gate: one line, 1-160 characters, not only whitespace."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(text) <= 160:
        raise ValueError("entry must be 1-160 characters")
    if text.startswith('"') and text.endswith('"'):
        raise ValueError("entry must not be wrapped in quotation marks")


def main() -> None:
    validate_entry(TEXT)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
