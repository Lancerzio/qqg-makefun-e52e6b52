from pathlib import Path


def main() -> None:
    joke = "At the roundabout, take any exit — the groundskeeper just put out a finish line."
    Path("/output/entry.txt").write_text(joke, encoding="utf-8")


if __name__ == "__main__":
    main()
