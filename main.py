import os

LINE = (
    "My screen-time report filed for custody of my attention span "
    "\u2014 and honestly, it has a strong case."
)


def main():
    # Gate self-check: /output/entry.txt must be UTF-8 text of
    # 1 to 200 characters, not only white space.
    assert 1 <= len(LINE) <= 200 and LINE.strip(), "line fails the gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
