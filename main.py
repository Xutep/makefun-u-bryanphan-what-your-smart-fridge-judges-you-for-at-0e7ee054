"""Smart fridge group-chat one-liner for the make.fun 2 AM bounty."""

import os

LINE = (
    "I'm filing a restraining order: fourth 2 AM visit, and you're "
    "still staring at the leftover rice like it'll blink first."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
    except OSError:
        target = "entry.txt"
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
