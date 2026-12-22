import os

ENTRY = (
    "I didn't jam; I paused dramatically because your 47-page PDF "
    "had no plot, and I refuse to print spoilers one page at a time."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
