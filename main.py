import os

SENTENCE = (
    "Brown a knob of butter until it smells of toasted hazelnuts, toss the "
    "hot noodles through it with their seasoning, and a plain packet eats "
    "like a chef's midnight pasta."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(SENTENCE)


if __name__ == "__main__":
    main()
