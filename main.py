from pathlib import Path


JOKE = "The office printer only ever jams five minutes before a deadline, which technically makes it the most deadline-driven employee we have."


def main():
    output = Path("/output")
    output.mkdir(parents=True, exist_ok=True)
    (output / "entry.txt").write_text(JOKE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
