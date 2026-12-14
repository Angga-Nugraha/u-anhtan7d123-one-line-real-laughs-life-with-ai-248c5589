"""Write the one-line AI-assistant entry to entry.txt (stdlib only)."""

import os
from pathlib import Path

ENTRY = (
    "I outsourced remembering to my AI, so now we both panic when the "
    "Wi-Fi drops and neither of us knows why we're in this room."
)


def validate_entry(text: str) -> str:
    """Enforce the bounty gate on a candidate entry and return it unchanged.

    The gate is: a real string of 1-140 characters, exactly one line, with
    no leading/trailing whitespace, no control characters (which covers
    tabs, carriage returns, and embedded newlines), and at least one
    alphanumeric character so whitespace/punctuation alone cannot pass.
    """
    if not isinstance(text, str):
        raise TypeError(f"entry must be str, got {type(text).__name__}")
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(text)}")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    for char in text:
        if ord(char) < 32 or ord(char) == 127:
            raise ValueError(f"entry contains control character U+{ord(char):04X}")
    if not any(char.isalnum() for char in text):
        raise ValueError("entry must contain at least one alphanumeric character")
    return text


def verify_written(target: Path, expected: str) -> None:
    """Read *target* back at the byte level and verify it holds *expected*.

    Checks the exact UTF-8 bytes (entry plus a single trailing newline),
    rejects a missing/extra trailing newline or any carriage return, then
    re-runs the full gate validation on the decoded body so what landed on
    disk -- not just what was in memory -- is proven to satisfy the gate.
    """
    if not target.is_file():
        raise FileNotFoundError(f"output file missing after write: {target}")
    raw = target.read_bytes()
    expected_bytes = (expected + "\n").encode("utf-8")
    if raw != expected_bytes:
        raise ValueError(
            f"read-back mismatch: {len(raw)} bytes on disk, "
            f"expected {len(expected_bytes)} bytes"
        )
    if not raw.endswith(b"\n") or raw.endswith(b"\n\n") or b"\r" in raw:
        raise ValueError("output must end with exactly one LF and contain no CR")
    body = raw.decode("utf-8")[:-1]  # strict decode; drop the trailing LF
    if validate_entry(body) != expected:
        raise ValueError("decoded read-back body differs from the entry")


def main() -> None:
    entry = validate_entry(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(entry + "\n", encoding="utf-8")
    verify_written(target, entry)


if __name__ == "__main__":
    main()
