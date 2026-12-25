"""Late because the cat sat on the shoes, under 160 characters."""

import os

LINE = (
    "Running late: the cat is sitting on both my shoes, staring like "
    "she pays rent, and I have already apologised to her twice."
)


def main() -> None:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if folder:
        os.makedirs(folder, exist_ok=True)
        with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)  # under the 160-character limit


if __name__ == "__main__":
    main()
