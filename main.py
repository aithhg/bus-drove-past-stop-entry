"""Straight Past His, Saluting — write the one sentence verbatim."""

from pathlib import Path

# The single sentence for this entry, kept verbatim.
salute_line = (
    "Yesterday the route inspector wrote my driver up for stopping at "
    "unlisted stops, so today I followed the rules perfectly and sailed "
    "straight past his, saluting."
)


def deliver_line() -> None:
    """Write the sentence to the output file, creating folders first."""
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(salute_line, encoding="utf-8")


def main() -> None:
    """Run the entry writer."""
    deliver_line()


if __name__ == "__main__":
    main()
