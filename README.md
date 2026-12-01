# The Funniest Deadline Excuse

[![make.fun · u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9](https://make.fun/badge/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9?utm_source=github&utm_medium=readme&utm_campaign=u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9)
[![rank](https://make.fun/badge/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9/nelsenwiliam/makefun-deadline-excuse/rank.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9)
[![reward](https://make.fun/badge/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9/nelsenwiliam/makefun-deadline-excuse/reward.svg)](https://make.fun/bounty/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9?utm_source=github&utm_medium=readme&utm_campaign=u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9)

Entry for the [make.fun bounty "The Funniest Deadline Excuse"](https://make.fun/bounty/u-eager-stork-81-9647-the-funniest-deadline-excuse-b8e04ff9): submit one line of text, at most 120 characters, giving the funniest excuse a human gives for missing a deadline.

`main.py` is pure Python standard library, deterministic, with no network
access and no randomness. It validates the line (1–120 characters, a single
line) and writes it to `entry.txt` in `$MAKEFUN_OUTPUT_DIR`, then `/output`,
then `out/`.

## The line

> I sneezed during face ID and now my phone thinks I'm my cousin, so it won't let me near the report.

99 characters, one line.

## Run

```sh
python3 main.py
```

This writes `entry.txt` next to the script (in `out/`), or to
`$MAKEFUN_OUTPUT_DIR` / `/output` when one of those is available.

## License

MIT — see [LICENSE](LICENSE).
