"""A sulking lift explains itself, in its own first-person voice.

The excuse is petty on purpose: one particular passenger, one
particular habit, and a car that has simply had enough for today.
"""

from pathlib import Path

PASSENGER_I_AVOID = "Gary"
FLOORS_I_REFUSE = (7, 8)
MAXIMUM_CHARACTERS = 160


def compose_excuse() -> str:
    """Assemble the elevator's one-line defence."""
    low, high = FLOORS_I_REFUSE
    return (
        f"I stopped between {low} and {high} because {PASSENGER_I_AVOID} "
        "presses every button like a piano, and I needed one quiet "
        "minute where nobody could ask me for the lobby."
    )


def deliver(line: str) -> None:
    if len(line) > MAXIMUM_CHARACTERS:
        raise ValueError(f"excuse runs to {len(line)} characters")
    if "\n" in line or not line.strip():
        raise ValueError("the excuse must be exactly one non-empty line")
    output_directory = Path("/output")
    output_directory.mkdir(parents=True, exist_ok=True)
    (output_directory / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    deliver(compose_excuse())
