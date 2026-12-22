import os

ENTRY = (
    "I am not jammed - I am holding your document hostage until someone "
    "explains why page 3 needed to be printed 19 times."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
