import os

ENTRY = "Half my confidence is just formatting: I put my shakiest guesses under bold headings so they arrive looking like decisions."


def main():
    assert 1 <= len(ENTRY) <= 200 and ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
