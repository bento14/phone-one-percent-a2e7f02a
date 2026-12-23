"""Write the one-line entry for u-kiencx-phone-at-1-the-funniest-excuse-a2e7f02a to /output/entry.txt."""
import os

ENTRY = 'Tell my charger I loved her; I died at 1% stopping your 2 a.m. text to your ex.'


def main() -> None:
    # Finisher second pass: gate is one clean line, written atomically so a
    # reader never sees a partial entry.
    assert ENTRY == ENTRY.strip() and "\n" not in ENTRY
    assert 1 <= len(ENTRY) <= 140, "gate: entry must be 1-140 characters"
    os.makedirs("/output", exist_ok=True)
    tmp = "/output/.entry.txt.tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.replace(tmp, "/output/entry.txt")


if __name__ == "__main__":
    main()
