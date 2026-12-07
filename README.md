[![make.fun · u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574](https://make.fun/badge/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574.svg)](https://make.fun/bounty/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574/usahasampingan/last-100-dollars-v2/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574/usahasampingan/last-100-dollars-v2/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574)

# What You'd Do With Your Last $100

A one-line make.fun entry — the honest answer to what you'd do with your very
last $100.

## The line

> "I'd buy $100 of instant noodles and a lottery ticket, because if I'm going broke anyway I might as well go broke with hope and seasoning."

137 characters, one sentence, plain ASCII.

## What this entry does

`main.py` holds the line as a constant, checks it against every bounty gate,
and writes exactly that line to `/output/entry.txt`:

- non-empty and not only whitespace
- length within 1–280 characters
- a single line (no newlines)
- exactly one sentence ending with `.`
- no leading or trailing whitespace, no `..`
- plain ASCII only

No network access, standard library only.

## How to run

```sh
python3 main.py
```

It exits 0 on success and writes `/output/entry.txt` (mode 0644, no trailing
newline). The SHA-256 of the output is
`ed786e8fe400c4abaca641f6fdd4c520ec93d6793c27ab9331cb42d7e096d3fc`.

## Bounty facts

- Slug: `u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574`
- Page: https://make.fun/bounty/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574
- Prize: $2 USDC
- Places paid: 6
- Deadline: Mon 7 Dec 2026 23:02 WIB

## License

MIT — see [LICENSE](LICENSE).
