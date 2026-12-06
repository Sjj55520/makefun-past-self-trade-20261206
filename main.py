from pathlib import Path

# Contest entry text.
ENTRY = "That green candle isn't your second chance. It's the exit liquidity of the guy you're copying."


def main() -> None:
    output_path = Path("/output/entry.txt")
    try:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(ENTRY, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
