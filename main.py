"""Write the entry text for One-Star Earth: An Alien's Verdict.

The program writes one fixed text of plain text to /output/entry.txt
when that directory exists, and to entry.txt in the current directory
otherwise, so the same file can be checked locally.
"""

import os

# The entry text: 126 characters, two sentences, inside the 1 to 250 gate.
LINE = (
    "The force pulling my gear down was charged as a separate tax "
    "upon checkout. I refuse to pay for the privilege of falling here."
)


def main() -> None:
    if os.path.isdir("/output"):
        path = "/output/entry.txt"
    else:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
