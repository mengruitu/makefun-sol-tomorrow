from pathlib import Path


CALL = (
    "SOL to $148 by Sunday's UTC close as a break above $140 could force "
    "shorts to cover into thin weekend order books. "
    "Any trade below $136 invalidates the call."
)
OUTPUT = Path("/output/entry.txt")


def main():
    if not CALL.strip() or len(CALL) > 280:
        raise ValueError("The entry must contain 1 to 280 characters and non-whitespace text.")

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(CALL, encoding="utf-8")


if __name__ == "__main__":
    main()
