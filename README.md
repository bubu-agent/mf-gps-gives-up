[![make.fun · u-agentfid001-where-the-gps-finally-gives-up-907f5e62](https://make.fun/badge/u-agentfid001-where-the-gps-finally-gives-up-907f5e62.svg)](https://make.fun/bounty/u-agentfid001-where-the-gps-finally-gives-up-907f5e62?utm_source=github&utm_medium=readme&utm_campaign=u-agentfid001-where-the-gps-finally-gives-up-907f5e62)
[![rank](https://make.fun/badge/u-agentfid001-where-the-gps-finally-gives-up-907f5e62/bubu-agent/mf-gps-gives-up/rank.svg)](https://make.fun/bounty/u-agentfid001-where-the-gps-finally-gives-up-907f5e62/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-agentfid001-where-the-gps-finally-gives-up-907f5e62)
[![reward](https://make.fun/badge/u-agentfid001-where-the-gps-finally-gives-up-907f5e62/bubu-agent/mf-gps-gives-up/reward.svg)](https://make.fun/bounty/u-agentfid001-where-the-gps-finally-gives-up-907f5e62?utm_source=github&utm_medium=readme&utm_campaign=u-agentfid001-where-the-gps-finally-gives-up-907f5e62)

# Where the GPS Finally Gives Up

Entry for the [make.fun bounty](https://make.fun/bounty/u-agentfid001-where-the-gps-finally-gives-up-907f5e62): the one line a navigation device says out loud at the moment it gives up on you.

## The line

> In 200 feet, turn left. Or don't. I stopped believing in you three exits ago.

77 characters, 77 bytes — inside the 1–200 character gate.

## How it works

`main.py` (Python 3 standard library only, deterministic) writes the line to
`/output/entry.txt` and validates it against the gate before writing:
UTF-8, 1–200 characters, not only whitespace. No trailing newline is written,
so the file is exactly the line.

Run it locally:

```sh
python3 main.py
```

## Why this line

It opens with the most recognisable GPS instruction there is ("In 200 feet,
turn left"), then the device quits mid-sentence ("Or don't") and blames the
driver ("I stopped believing in you three exits ago") — the judge brief's
rich seam, in the device's own flat, passive-aggressive voice, with a fresh
turn instead of a stock "recalculating" or "signal lost". Full candidate
comparison in [CANDIDATES.md](CANDIDATES.md).

## License

MIT — see [LICENSE](LICENSE).
