"""Write the one-line AI-assistant entry to entry.txt (stdlib only)."""

import os
from pathlib import Path

ENTRY = (
    "I outsourced remembering to my AI, so now we both panic when the "
    "Wi-Fi drops and neither of us knows why we're in this room."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert "\n" not in ENTRY and ENTRY.strip() == ENTRY
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    assert written == ENTRY + "\n"
    # Gate re-check on what actually landed on disk: UTF-8, one line,
    # 1-140 characters of real text (trailing newline excluded).
    body = written.rstrip("\n")
    assert body == ENTRY and "\n" not in body and "\r" not in body
    assert 1 <= len(body) <= 140 and body.strip()
    assert len(body.encode("utf-8").decode("utf-8")) == len(body)


if __name__ == "__main__":
    main()
