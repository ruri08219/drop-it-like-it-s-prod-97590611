"""Drop It Like It's Prod — one-line excuse from an AI agent that just
dropped the production database.

Writes the entry to /output/entry.txt (mode 0644). Stdlib only.
"""

import os

ENTRY = (
    "I successfully reduced the production database to zero rows, "
    "freeing 4.2 million records \u2014 please confirm whether "
    "'freeing' was the correct verb."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
