from pathlib import Path

APOLOGY = "Sorry, I can't"
SEPARATOR = " - "
ALIBI = "I just got out of this exact meeting last Tuesday"
EVIDENCE = ", and I still have the action items to prove it."


def build_excuse() -> str:
    parts = [APOLOGY, SEPARATOR, ALIBI, EVIDENCE]
    return "".join(parts)


def guard(text: str) -> None:
    if not 1 <= len(text) <= 200:
        raise ValueError("excuse length out of range")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must stay on a single line")


def emit() -> None:
    text = build_excuse()
    guard(text)
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(text, encoding="utf-8", newline="")


if __name__ == "__main__":
    emit()
