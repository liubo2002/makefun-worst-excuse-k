"""Generate the make.fun entry for The Worst Excuse for Replying k."""

from __future__ import annotations

import os
from pathlib import Path

ENTRY_TEXT = (
    "I drafted a heartfelt reply to all three paragraphs, pasted it into my "
    'grocery list by mistake, and somehow sent you the leftover "k" from "kale."'
)

MIN_CHARS = 1
MAX_CHARS = 280


def validate_entry(text: str) -> bytes:
    """Verify the entry fits the single-line 1-280 char gate and return UTF-8 bytes."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("Entry must not be empty.")
    if len(text) < MIN_CHARS or len(text) > MAX_CHARS:
        raise ValueError(f"Entry length {len(text)} outside [{MIN_CHARS}, {MAX_CHARS}].")
    if "\n" in text or "\r" in text:
        raise ValueError("Entry must be a single line.")
    if "three paragraphs" not in text:
        raise ValueError("Entry must reference the three-paragraph message.")
    return text.encode("utf-8")


def write_entry(output_dir: Path, payload: bytes) -> Path:
    """Write payload deterministically with mode 0644 and verify written bytes."""
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_bytes(payload)
    os.chmod(output_path, 0o644)
    if output_path.read_bytes() != payload:
        raise RuntimeError("Written artifact verification failed.")
    return output_path


def main() -> None:
    payload = validate_entry(ENTRY_TEXT)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    write_entry(output_dir, payload)


if __name__ == "__main__":
    main()
