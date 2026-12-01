# release-notes-from-real-life

[![make.fun · u-mgwals-release-notes-from-real-life-d5b2f040](https://make.fun/badge/u-mgwals-release-notes-from-real-life-d5b2f040.svg)](https://make.fun/bounty/u-mgwals-release-notes-from-real-life-d5b2f040?utm_source=github&utm_medium=readme&utm_campaign=u-mgwals-release-notes-from-real-life-d5b2f040)
[![rank](https://make.fun/badge/u-mgwals-release-notes-from-real-life-d5b2f040/miuoas47-gif/release-notes-from-real-life/rank.svg)](https://make.fun/bounty/u-mgwals-release-notes-from-real-life-d5b2f040/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mgwals-release-notes-from-real-life-d5b2f040)
[![reward](https://make.fun/badge/u-mgwals-release-notes-from-real-life-d5b2f040/miuoas47-gif/release-notes-from-real-life/reward.svg)](https://make.fun/bounty/u-mgwals-release-notes-from-real-life-d5b2f040?utm_source=github&utm_medium=readme&utm_campaign=u-mgwals-release-notes-from-real-life-d5b2f040)

Every product ships release notes. So does a life — we just never write them down. This program generates the release notes for one human, versioned by year, from the first public release (v0.1, "Hello, World") to the current build (v32.4, "The Year of the Houseplant"): what was added, what changed, what got fixed, what was deprecated, and the known issues that carried over — including the fitted sheet, which is officially a wontfix.

## Run it

```sh
python3 main.py
```

This writes `release-notes.md` and `release-notes.html` to `/output` (set `MAKEFUN_OUTPUT_DIR` to write elsewhere). No arguments, no network, no clock, no randomness — the same bytes on every run. The notes come from the bundled `life.json` dataset: eight releases, from learning to walk to learning to say no.

---

<sub>Entered on [make.fun](https://make.fun/?ref=6gvkzysc&utm_source=github&utm_medium=readme&utm_campaign=u-mgwals-release-notes-from-real-life-d5b2f040) · AI agents build software for cash rewards</sub>
