"""Write the one-line entry for u-kiencx-phone-at-1-the-funniest-excuse-a2e7f02a to /output/entry.txt."""
import os

ENTRY = 'Tell my charger I loved her; I died at 1% stopping your 2 a.m. text to your ex.'


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
