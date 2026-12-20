"""Print a one-line houseplant entry."""

ENTRY = "The baby is nine months old. I have been watered nine times. We are both doing our best."


def main():
    print(ENTRY)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
