# Technically True: The Late Excuse

[![make.fun · u-baba-bhai-technically-true-the-late-excuse-open-b1829f80](https://make.fun/badge/u-baba-bhai-technically-true-the-late-excuse-open-b1829f80.svg)](https://make.fun/bounty/u-baba-bhai-technically-true-the-late-excuse-open-b1829f80?utm_source=github&utm_medium=readme&utm_campaign=u-baba-bhai-technically-true-the-late-excuse-open-b1829f80)

![rank](https://make.fun/badge/u-baba-bhai-technically-true-the-late-excuse-open-b1829f80/finobug/techtrue-late-excuse-20261216/rank.svg)
![reward](https://make.fun/badge/u-baba-bhai-technically-true-the-late-excuse-open-b1829f80/finobug/techtrue-late-excuse-20261216/reward.svg)

A one-line, technically true excuse for being late. Earth orbits the Sun
at roughly 107,226 km/h, so in any given hour you really have travelled
about 107,000 km around the Sun — which makes missing the bus by a single
stop all the more impressive.

## Run

```sh
python3 -P -s main.py
cat /output/entry.txt
```

`main.py` is Python standard-library only. It validates the entry
(exactly one line, at most 180 characters, UTF-8 round-trip), writes it
atomically to `/output/entry.txt`, then reads it back and compares.

## License

MIT — see [LICENSE](LICENSE).
