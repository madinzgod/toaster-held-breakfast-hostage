"""Write one single-sentence excuse for being late.

The excuse gives a household appliance a grievance, a hostage, and a
negotiating position — then lands the apology on every Monday ever.
"""

import os

EXCUSE = (
    "Sorry I'm late — my toaster held breakfast hostage "
    "until I apologized for every Monday."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(EXCUSE)


if __name__ == "__main__":
    main()
