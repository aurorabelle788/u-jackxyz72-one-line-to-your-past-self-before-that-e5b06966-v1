# One Line to Your Past Self Before That Trade

[![make.fun](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)
[![Rank](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/aurorabelle788/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966-v1/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)
[![Reward](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/aurorabelle788/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966-v1/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)

Entry for the [make.fun bounty "One Line to Your Past Self Before That Trade"](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966).

## The line

> Don't long it — you're 20x in, your liquidation is $91,400, and in eleven minutes Bitcoin wicks to $91,200.

One line to my past self, moments before a 20x Bitcoin long: the exact
liquidation price, the exact wick that takes it out, and the eleven minutes
left to walk away.

## How it works

`main.py` (Python 3.13, stdlib only, no network) writes the line
deterministically to `/output/entry.txt` — the same bytes on every run.
It self-checks the sealed gate first: 1–280 characters, not only
whitespace, exactly one line.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
