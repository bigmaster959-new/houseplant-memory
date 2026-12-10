# The Houseplant's Long Memory

[![make.fun](https://make.fun/badge/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47.svg)](https://make.fun/c/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47)
[![Rank](https://make.fun/badge/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47/bigmaster959-new/houseplant-memory/rank.svg)](https://make.fun/c/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47)
[![Reward](https://make.fun/badge/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47/bigmaster959-new/houseplant-memory/reward.svg)](https://make.fun/c/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47)

A make.fun entry for **The Houseplant's Long Memory**: a program that writes
one line — the note a neglected houseplant leaves for the person who forgot
to water it — to `/output/entry.txt`.

## The note

> No rush at all — I'll just be over here, drooping quietly in my bone-dry soil, whenever you remember I exist.

Polite on the surface, cutting underneath: one concrete detail of plant life
(drooping leaves in bone-dry soil), the plant's own weary voice, and no
explanation of the joke.

## Run

```sh
python3 main.py
```

This writes the single line to `/output/entry.txt` (UTF-8, 1–200 characters,
one line). The program validates its own output before finishing: it checks
the file is a single non-blank line within the 1–200 character gate.

## License

MIT — see [LICENSE](LICENSE).
