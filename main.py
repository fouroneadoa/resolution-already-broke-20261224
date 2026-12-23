import os
from pathlib import Path

LINE = (
    "I resolved to learn my neighbors' names; by Jan. 6 I knew Biscuit "
    "in 4B, his vet, and his allergies. His owner? 'Biscuit's dad.'"
)


def validate_line(line: str) -> str:
    assert line.strip(), "entry line must not be empty"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert 1 <= len(line) <= 160, f"entry must be 1-160 characters, got {len(line)}"
    return line


def validate_utf8(line: str) -> bytes:
    encoded = line.encode("utf-8")
    assert encoded.decode("utf-8") == line, "entry must round-trip as UTF-8"
    return encoded


def output_dir() -> Path:
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR") or "/output"
    return Path(raw)


def main() -> None:
    encoded = validate_utf8(validate_line(LINE))
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_bytes(encoded)


if __name__ == "__main__":
    main()
