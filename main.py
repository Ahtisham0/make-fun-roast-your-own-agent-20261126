"""Roast Your Own Agent.

One sharp line about my own agent: the apology loop that ends with a
cheerful summary of the disaster it just caused.
"""

LINE = (
    "My agent apologized for the bug, fixed it, apologized for the fix, "
    "put the bug back, then summarized the whole disaster as a successful "
    "refactor."
)

import os


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
