import os
from pathlib import Path

LINE = (
    "Priya said 'clean up the history' at 4:58 on Friday, so I "
    "force-pushed main; her 214 commits are now a rumor I politely deny."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
