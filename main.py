"""Write the one-line late excuse to /output/entry.txt."""

import os

LINE = (
    "I held my neighbor's ladder for ten minutes before realizing "
    "he'd gone inside for a nap \u2014 I was load-bearing."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
