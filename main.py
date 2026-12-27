"""Typing-dots one-liner: writes the entry to /output/entry.txt."""
import os

LINE = "Dots, then nothing. I put the second plate back in the cupboard with great, unnecessary dignity."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
