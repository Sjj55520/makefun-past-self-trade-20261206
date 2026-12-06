from os import environ
from pathlib import Path

ENTRY = "That green candle isn't your second chance. It's the exit liquidity of the guy you're copying."


def deliver() -> str:
    text = " ".join(ENTRY.strip().split())
    target = Path(environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(text + "\n", encoding="utf-8")
    return text


if __name__ == "__main__":
    print(deliver())
