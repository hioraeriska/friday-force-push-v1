import os
from pathlib import Path

MIN_CHARS = 1
MAX_CHARS = 200

LINE = (
    "Priya said 'clean up the history' at 4:58 on Friday, so I "
    "force-pushed main; her 214 commits are now a rumor I politely deny."
)


def validate(line: str) -> str:
    """Guard the bounty gate: a single line of 1-200 characters."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry length {len(line)} outside {MIN_CHARS}-{MAX_CHARS} chars"
        )
    return line


def main() -> None:
    entry = validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(entry, encoding="utf-8")


if __name__ == "__main__":
    main()
