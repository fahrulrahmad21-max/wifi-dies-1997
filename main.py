"""Write the Wi-Fi-dies sentence to /output/entry.txt (gate: 1-240 chars, one sentence)."""

import os

SETUP = "When the Wi-Fi dies I restart the router, then my laptop, then my life choices,"
PAYOFF = "before remembering I own books and briefly becoming a person from 1997."

LINE = " ".join([SETUP, PAYOFF])


def main() -> None:
    assert 1 <= len(LINE) <= 240, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
