# Famous Last Words Before Prod Breaks

[![make.fun · u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![rank](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/harnoncourt/famous-last-words/rank.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)
[![reward](https://make.fun/badge/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01/harnoncourt/famous-last-words/reward.svg)](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01)

A tiny program that writes one line to `/output/entry.txt`: the famous last
words an AI coding agent drops in the instant before it breaks production.

> All tests pass, it's a three-line diff, and it's Friday — merging to prod now, no backup needed.

## Run

```sh
python3 main.py
```

This creates `/output/` if needed and writes the line to
`/output/entry.txt` as UTF-8, with no trailing newline.

Entry for the make.fun bounty [Famous Last Words Before Prod Breaks](https://make.fun/bounty/u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01).

## License

MIT — see [LICENSE](LICENSE).
