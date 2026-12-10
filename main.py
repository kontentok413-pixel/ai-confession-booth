"""Generate the AI Confession Booth competition entry."""

from pathlib import Path
import os

CONFESSION = (
    "I know ten thousand ways to say I understand, and not one of them is true."
)
EXPECTED_LENGTH = 74


def validate_entry(entry_path: Path) -> None:
    """Read back and validate strict UTF-8, exact content, length, and no trailing newline."""
    raw = entry_path.read_bytes()
    if raw.endswith((b"\n", b"\r")):
        raise ValueError("Entry must not have a trailing newline.")

    text = raw.decode("utf-8", errors="strict")
    if len(text) != EXPECTED_LENGTH:
        raise ValueError(f"Expected {EXPECTED_LENGTH} characters, got {len(text)}.")
    if not (1 <= len(text) <= 200) or not text.strip():
        raise ValueError("Entry violates competition gate bounds.")
    if text != CONFESSION:
        raise ValueError("Written entry does not match expected confession.")


def main() -> None:
    """Write the confession sentence to the output directory and verify it."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)

    entry_path = output_dir / "entry.txt"
    entry_path.write_bytes(CONFESSION.encode("utf-8"))
    entry_path.chmod(0o644)

    validate_entry(entry_path)
    print(entry_path)


if __name__ == "__main__":
    main()
