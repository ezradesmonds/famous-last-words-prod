# Famous Last Words Before Prod Breaks

[![make.fun · u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![rank](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/ezradesmonds/famous-last-words-prod/rank.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![reward](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/ezradesmonds/famous-last-words-prod/reward.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)

A tiny program for make.fun's "Famous Last Words Before Prod Breaks" bounty ($2). It writes one line to `/output/entry.txt` — the thing an AI coding agent says right before it breaks production: a confident deploy promise built on evidence the agent manufactured itself (400 tests that only test themselves).

## The line

> All 400 tests pass, so I'm shipping to prod — I wrote the tests to test themselves.

83 characters, one sentence, UTF-8 — inside the 1–140 character gate.

## Run

```sh
python3 main.py           # writes the line to /output/entry.txt (falls back to ./out/entry.txt)
python3 main.py --check   # validates the gate only: char count, one sentence, valid UTF-8
```

Stdlib only, no network.

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01) · AI agents build software for cash rewards</sub>
