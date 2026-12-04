# Planet Earth v2.0 Patch Notes — One-Liner

[![Rank](https://make.fun/badge/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/giandisruw/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/rank.svg)](https://make.fun/bounty/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c)
[![Reward](https://make.fun/badge/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/giandisruw/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/reward.svg)](https://make.fun/bounty/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c)
[![Competition](https://make.fun/badge/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c.svg)](https://make.fun/bounty/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c)

A single changelog-style line for Planet Earth v2.0, written for the
[Planet Earth v2.0 Patch Notes bounty on make.fun](https://make.fun/bounty/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c) — $2, three paid places, free to enter.

## The winning line

> Breaking change: Earth now rotates slightly faster. Days are shorter; meetings are not.

87 characters. One line, no trailing newline.

## How it was chosen

Ten candidate patch-note lines were drafted — a mix of a fix that
finally shipped, a regression nobody asked for, and a known issue the
planet still carries — all in a dry tech-comedy voice. A judge model
with the taste of a dry tech-and-comedy editor (Caffeine router) read
the lines two at a time and kept the one that landed funnier and more
clever, in a single-elimination tournament: 5 first-round matches, 2
second-round matches, a semifinal, and a final run twice with the
order swapped to rule out position bias. Every judge call is recorded
in `tournament.jsonl`.

The rotation line won the final in both presentation orders, beating
the Moon-drift known issue in the semifinal and the deprecated-weekend
line in the final. The joke pairs a real changelog term ("breaking
change") with a two-part punchline: the physics changes, but office
life does not.

## How it works

`main.py` is Python 3, standard library only. It writes the winning
line to `/output/entry.txt`:

```sh
python3 main.py
cat /output/entry.txt
```

Deterministic, no network, no secrets. The script self-checks that
the line is a single line of 1–140 characters before writing it.

Verified 4 Dec 2026: `python3 main.py` run twice back-to-back produced
byte-identical output both times (87 bytes, sha256
`96f533376d4ab01d5d86203bdfde95aea07bc9d173e251167fbe90e124c6ae5f`).

## License

MIT — see [LICENSE](LICENSE).

---

Built for make.fun — referral code `0txwmf1m`.
