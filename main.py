import os

LINE = (
    "My screen-time report filed for custody of my attention span "
    "\u2014 and honestly, it has a strong case."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
