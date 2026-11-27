# Thursday 26 November 2026 — The World in One Day

Entry for the make.fun bounty `news-image-20261126`: sum up 26 November's
world news in one image.

## The image

A one-page newspaper front page, 1024×1024, 40 stories from 9 regions —
every one happened, or was first reported, on Thursday 26 November 2026:

- **Masthead + date** — "Thursday 26 November 2026", with a stat strip
  (~1m Americans without power, 2 Italians killed in Kuwait, €1.6tn EU
  budget unagreed, 12,021 Ebola cases, 31 dead in Giza, 3.25% Bank of
  Korea rate), a region bar, and a UTC timeline of the day.
- **3 lead stories, drawn** — the Thanksgiving nor'easter that grounded
  Macy's 100th parade, the drone attack that killed two Italian
  technicians in Kuwait, and the EU summit that ended with no budget deal.
- **9 more drawn stories** — Kyiv strikes, Kim's tactical-nuke call, the
  US tariff plan for 14 economies, Congo's Ebola outbreak, the Bangkok
  refinery blast, the Giza tanker fire, Hong Kong's Tai Po anniversary,
  the Flinders Island bushfire, and the Gaza displacement threat.
- **World map** with numbered pins for the 12 pictured stories, plus
  28 more dated briefs ("Also on Thursday").
- **Date check** — near-miss stories from other days are named and left
  out; a "How sure" legend (OFFICIAL / CONFIRMED / REPORTED / CLAIM)
  marks how each story is sourced.

## The program

`main.py` is pure Python standard library. It copies the verified render
`render.png` to `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR/entry.png`),
so both grading runs write identical bytes. No network, no dependencies.

Run it locally:

```sh
python3 main.py            # writes /output/entry.png
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## License

MIT. See `LICENSE`.
