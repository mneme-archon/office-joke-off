"""Write the office joke to /output/entry.txt."""
from pathlib import Path


JOKE = "The office printer only ever jams five minutes before a deadline, which technically makes it the most deadline-driven employee we have."


def write_joke(output_path):
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(JOKE + "\n", encoding="utf-8")


if __name__ == "__main__":
    write_joke("/output/entry.txt")
