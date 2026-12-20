import os

LINE = "I didn't forget your birthday, I waited 11 months so the surprise would be undetectable — cake's in the car, candles lit, please act shocked when I honk."


def main():
    assert "\n" not in LINE and len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
