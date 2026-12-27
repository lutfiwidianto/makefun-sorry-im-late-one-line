"""Emit the late-reply excuse for the make.fun one-line contest."""

import os
from pathlib import Path

EXCUSE = (
    "Sorry, I answered you out loud in the kitchen, my fridge hummed "
    "back, and I accepted its blessing and made tea to celebrate."
)


def check(text: str) -> None:
    if not text or len(text) > 160:
        raise SystemExit("excuse must hold between 1 and 160 characters")
    if text.strip() != text or any(mark in text for mark in "\n\r\t"):
        raise SystemExit("excuse must sit on one clean line")


def main() -> None:
    check(EXCUSE)
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(EXCUSE + "\n", encoding="utf-8")
    target.chmod(0o644)


if __name__ == "__main__":
    main()
