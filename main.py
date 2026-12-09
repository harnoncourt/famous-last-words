"""Write the famous last words an AI coding agent says before prod breaks.

Running this program writes exactly one line of text (with no trailing
newline) to /output/entry.txt.
"""

from pathlib import Path

LINE = "All tests pass, it's a three-line diff, and it's Friday — merging to prod now, no backup needed."

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    if not LINE or len(LINE) > 140:
        raise SystemExit(
            f"Entry line must be 1-140 characters, got {len(LINE)}; refusing to write."
        )
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
