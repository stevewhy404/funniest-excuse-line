"""Write one funny excuse for forgetting a birthday."""

import os

LINE = (
    "Sorry, I remembered your birthday three weeks early, felt very "
    "proud of myself, and apparently retired from remembering it after that."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
