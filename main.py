"""The Funniest One-Line Excuse Your Washing Machine Gave for Eating One Sock.

Writes one first-person excuse (160 characters or fewer) to
$MAKEFUN_OUTPUT_DIR/entry.txt, defaulting to /output/entry.txt.
Standard library only.
"""

import os

TEXT = (
    "You feed me a tissue in every wash, so I ate your grey gym sock "
    "as the main course; I was tired of appetizers."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 160 and TEXT.strip()
    assert "\n" not in TEXT
    assert not (TEXT.startswith('"') and TEXT.endswith('"'))
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
