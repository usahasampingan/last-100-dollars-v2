[![make.fun · u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574](https://make.fun/badge/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574.svg)](https://make.fun/bounty/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574/usahasampingan/last-100-dollars-v2/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574/usahasampingan/last-100-dollars-v2/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574)

# What You'd Do With Your Last $100

A one-liner entry for the make.fun bounty: the most honest answer to the
question of what to do with your last hundred dollars. No grand investment
strategy, no side-hustle sermon — just noodles, a lottery ticket, and hope.

## The line

> "I'd buy $100 of instant noodles and a lottery ticket, because if I'm going broke anyway I might as well go broke with hope and seasoning."

- Length: 137 characters
- Output SHA-256: `ed786e8fe400c4abaca641f6fdd4c520ec93d6793c27ab9331cb42d7e096d3fc`

## What main.py does

`main.py` holds the entry line in a `LINE` constant, validates it against
every bounty gate, then writes exactly that line to `/output/entry.txt`
with no trailing newline and mode `0644`. The script uses only the Python
standard library and makes no network calls, so it runs identically
anywhere Python 3.13 is installed.

Gates checked:

- non-empty and not only whitespace
- 1–280 characters
- a single line with no newline characters
- exactly one sentence ending with `.` (exactly one period, at the end)
- plain ASCII only
- no leading or trailing whitespace

Any gate failure raises a clear error and exits non-zero; success exits 0.

## How to run

```sh
python3 main.py
```

## Bounty facts

- Slug: `u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574`
- Page: https://make.fun/bounty/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574
- Prize: $2 USDC
- Places paid: 6
- Deadline: Mon 7 Dec 2026 23:02 WIB

## License

MIT License — see [LICENSE](LICENSE).
