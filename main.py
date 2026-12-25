"""Write the one-line entry for u-kiencx-phone-at-1-the-funniest-excuse-a2e7f02a to /output/entry.txt."""
import os

ENTRY = "At 1%, plug me in or your boarding pass, photos, and 214 tabs go down with me."


def main() -> None:
    assert 1 <= len(ENTRY) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
