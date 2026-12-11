import os

TEXT = (
    "Restart required to install updates: nothing you asked for, one "
    "icon moved, Bluetooth may die, and your 43 unsaved tabs have exactly 10 "
    "minutes to say their goodbyes."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
