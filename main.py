"""The cat's formal one-line resignation letter."""

import os

LINE = (
    "Dear human, I resign: the 6 a.m. yowling was unpaid overtime, the "
    "litter box a hostile workplace, and I accept treats as severance."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
