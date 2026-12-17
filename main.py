"""Smart fridge group-chat one-liner for the make.fun 2 AM bounty."""

import os

LINE = (
    "I'm filing a restraining order: fourth 2 AM visit, and you're "
    "still staring at the leftover rice like it'll blink first."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
