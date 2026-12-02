"""Write the one-line entry for this make.fun Mini to /output/entry.txt.

Stdlib only. No network, no clock, no reads outside this file.
"""

from pathlib import Path

# The entry is exactly one line; the judge reads it as written, so the horoscope's twist has to land before the line ends.
ENTRY = "Today the stars say your code will compile on the first try — which means the bug is in production, hiding, and it already knows your name and your password."

OUT = Path("/output/entry.txt")


def main() -> None:
    """Write ENTRY to OUT, creating the output directory if needed."""
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
