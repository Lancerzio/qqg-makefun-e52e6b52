from pathlib import Path


def main():
    joke = "At the roundabout, take any exit — the groundskeeper is starting to count your laps."
    Path("/output/entry.txt").write_text(joke, encoding="utf-8")


if __name__ == "__main__":
    main()
