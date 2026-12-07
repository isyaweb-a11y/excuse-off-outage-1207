"""The One-Line Excuse-Off: the bot's deadpan line after breaking production."""

import os

ENTRY = (
    "The deploy flipped the feature flag at 03:00, the cache warmed itself "
    "with yesterday's prices, and the bot just watched the checkout queue "
    "file past like a parade."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, "entry must be 1-180 characters"
    folder = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
