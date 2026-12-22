"""Your Phone at 3%: A One-Line Comedy Contest entry.

Writes one original funny sentence (at most 140 characters), spoken by a
phone whose battery has just hit 3%, to /output/entry.txt.

The line was picked from a shortlist of different mechanisms (revenge
leak, alibi refusal, hostage negotiation over a boarding pass, a dramatic
will, blaming the owner for ignoring the 20% warning, an emotional-debt
bill, flashlight misuse, outsourced sense of direction, and others).
The winner sets up a dying phone's one last act as a choice between a
useful function and a petty one, and lands its twist on the final words.
"""

import os

LINE = (
    "At 3%, I have power for one last act: set your alarm "
    "or text your ex 'u up?'—and I'm leaning ex."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
