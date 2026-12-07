"""Write the office joke to /output/entry.txt."""
from pathlib import Path


JOKE = "The office fridge has a camera now, so I steal yogurt wearing a competitor’s lanyard."


def write_joke(output_path):
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(JOKE + "\n", encoding="utf-8")


if __name__ == "__main__":
    write_joke("/output/entry.txt")
