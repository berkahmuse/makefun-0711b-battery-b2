import os

LINE = "I'm at 3%: just enough left to confirm your ex saw your story, understood it, and kept scrolling."


def main():
    text = LINE + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8", newline="\n") as f:
            f.write(text)


if __name__ == "__main__":
    main()
