"""It Waited Until 3 A.M. to Ruin Monday.

Writes the one-line honest restart popup to /output/entry.txt.
The line is the entry: a forced overnight restart, nothing saved,
and a Monday morning where only the update is ready for work.
"""

import os

SETUP = "I restarted at 3:07 a.m. and saved nothing."
PUNCHLINE = "Happy Monday — the update is the only one of us ready for work."
LINE = f"{SETUP} {PUNCHLINE}"


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
