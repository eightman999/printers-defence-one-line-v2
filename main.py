import os
from pathlib import Path

MESSAGE = "Please understand: I printed it perfectly in the other office, the one where somebody refilled my paper tray."


def main():
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(MESSAGE + "\n")


if __name__ == "__main__":
    main()
