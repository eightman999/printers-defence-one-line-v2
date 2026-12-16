import os
from pathlib import Path

MESSAGE = "In my defence, you clicked Print fourteen times, so I assumed we were publishing a book and I was pacing the chapters."


def main():
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(MESSAGE + "\n")


if __name__ == "__main__":
    main()
