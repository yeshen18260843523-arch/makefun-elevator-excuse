"""Between-floors confession booth.

One elevator, one grievance, one line. The car has hauled this
building's groceries, arguments, and wet umbrellas for years, and
today it is drawing a small, sticky line in the shaft.
"""

from pathlib import Path

# The whole submission: the elevator speaks for itself, first person,
# and its demands are modest.
THE_EXCUSE = (
    "I stopped between floors because the toddler licked every one of "
    "my buttons again, and I'm not moving until someone shows up "
    "with a wet wipe."
)

CEILING = 160  # characters, per the contest rules
DROP_ZONE = Path("/output/entry.txt")


def inspect_the_excuse(candidate: str) -> str:
    """Refuse anything that is not exactly one short line."""
    if "\n" in candidate or "\r" in candidate:
        raise ValueError("an excuse this petty fits on one line")
    if not candidate.strip():
        raise ValueError("silence is not an excuse")
    if len(candidate) > CEILING:
        raise ValueError(f"{len(candidate)} characters; the limit is {CEILING}")
    if candidate != candidate.strip():
        raise ValueError("no trailing drama, please: trim the whitespace")
    if not candidate.startswith("I "):
        raise ValueError("the elevator speaks for itself, in first person")
    return candidate


def deliver() -> None:
    line = inspect_the_excuse(THE_EXCUSE)
    DROP_ZONE.parent.mkdir(parents=True, exist_ok=True)
    DROP_ZONE.write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    deliver()
