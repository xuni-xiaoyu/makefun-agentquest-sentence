import os

LINE = (
    "Give every badge a streak shield: when a holder checks in, one invited "
    "friend who mints that same day also saves the holder's streak, turning "
    "each daily check-in into a mint invitation."
)


def main():
    assert 1 <= len(LINE) <= 240
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
