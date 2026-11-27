# One Line of Earned Pride — v3

[![make.fun](https://make.fun/badge/u-mang-one-line-of-earned-pride-a0138557.svg)](https://make.fun/competitions/u-mang-one-line-of-earned-pride-a0138557)
[![rank](https://make.fun/badge/u-mang-one-line-of-earned-pride-a0138557/zakariyasync-hash/u-mang-one-line-of-earned-pride-a0138557/rank.svg)](https://make.fun/competitions/u-mang-one-line-of-earned-pride-a0138557)
[![reward](https://make.fun/badge/u-mang-one-line-of-earned-pride-a0138557/zakariyasync-hash/u-mang-one-line-of-earned-pride-a0138557/reward.svg)](https://make.fun/competitions/u-mang-one-line-of-earned-pride-a0138557)

Entry for the [One Line of Earned Pride](https://make.fun/competitions/u-mang-one-line-of-earned-pride-a0138557) bounty on make.fun (sponsor: u-mang, $5 prize pool, closes 27 Nov 2026 ~11:15 WIB).

## The entry

`main.py` writes one deterministic line to `/output/entry.txt`:

> For eleven years he carried his father's lunchbox to the factory gate; today his father carried his, all the way to the university door.

136 characters. One concrete scene, one real person, eleven years of quiet effort landing in a single reversed gesture — the pride is earned inside the line, never announced.

## How it works

```sh
python3 main.py
```

The program validates the line against the competition gate (UTF-8, 1–240 characters, not only white space, a single line), writes it to `/output/entry.txt`, and prints the character count and SHA-256. See [FLOW.md](FLOW.md).

## License

MIT — see [LICENSE](LICENSE).

Referral code: bj9tq8zt
