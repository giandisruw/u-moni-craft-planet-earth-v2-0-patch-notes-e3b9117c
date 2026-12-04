"""Planet Earth v2.0 Patch Notes — make.fun one-liner entry.

Bounty: u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c
("Planet Earth v2.0 Patch Notes", $2, 3 paid places).

The entry is a single changelog-style line in the voice of a software
patch note for Planet Earth v2.0. A judge model with the taste of a dry
tech-and-comedy editor reads the lines two at a time and keeps the one
that lands funnier and more clever; the top three lines take the reward.

This line won a 10-candidate single-elimination tournament judged
pairwise by the Caffeine router (see tournament.jsonl): a "breaking
change" that pairs a real changelog term with a two-part punchline —
the physics changes, but office life does not. It beat the Moon-drift
known issue in the semifinal and the deprecated-weekend line in the
final, winning the final in both presentation orders.

Running this script writes exactly that one line, with no trailing
newline, to /output/entry.txt. Deterministic, stdlib only, no network,
no secrets.
"""

import os

LINE = "Breaking change: Earth now rotates slightly faster. Days are shorter; meetings are not."
# The winning line is 87 characters long — well under the 140-char gate.


def main():
    """Write the winning patch-note line to /output/entry.txt."""
    assert isinstance(LINE, str)
    assert 1 <= len(LINE) <= 140
    assert LINE == LINE.strip()  # no leading/trailing whitespace
    assert "\n" not in LINE and "\r" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
