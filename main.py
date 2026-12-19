"""Write the day-three agent status update to the grader's output file."""

from pathlib import Path

LINE = (
    "Day three update: the five-minute task is now load-bearing, I have "
    "named the error, and we are both pretending this was the plan."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
