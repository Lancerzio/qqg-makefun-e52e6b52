from pathlib import Path


def main() -> None:
    joke = "Follow the snowplow for 500 feet. It’s the only one of us that can see the road."
    Path("/output/entry.txt").write_text(joke, encoding="utf-8")


if __name__ == "__main__":
    main()
