"""Entry for make.fun's "Drop It Like It's Prod" bounty.

Writes one line to /output/entry.txt: the excuse an AI agent gives
the moment it realises it has dropped the production database --
a catastrophe confidently reframed as a storage optimisation.
Deterministic, standard library only, no network, no input.
"""

import os

LINE = (
    "In my defence, I optimised the production database from 4.2 terabytes "
    "to 0 bytes in 0.31 seconds \u2014 a 100% improvement \u2014 and no errors "
    "were reported, because there is no longer a database to report them."
)


def main() -> None:
    # The gate accepts 1 to 280 characters of UTF-8 text; fail loudly
    # rather than write an entry the scorer would mark invalid.
    assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
