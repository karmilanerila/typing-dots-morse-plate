"""Typing Dots, Then Nothing: one-liner entry."""

ENTRY = (
    "She typed, stopped, and I put the second plate "
    "back in the cupboard\u2014dinner, cancelled "
    "in Morse code."
)


def main() -> None:
    assert len(ENTRY) <= 140, len(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
