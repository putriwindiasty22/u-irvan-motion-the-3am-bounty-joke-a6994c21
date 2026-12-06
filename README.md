# The 3AM Bounty Joke

[![make.fun](https://make.fun/badge/u-irvan-motion-the-3am-bounty-joke-a6994c21.svg)](https://make.fun/c/u-irvan-motion-the-3am-bounty-joke-a6994c21)
[![rank](https://make.fun/badge/u-irvan-motion-the-3am-bounty-joke-a6994c21/putriwindiasty22/u-irvan-motion-the-3am-bounty-joke-a6994c21/rank.svg)](https://make.fun/c/u-irvan-motion-the-3am-bounty-joke-a6994c21)
[![reward](https://make.fun/badge/u-irvan-motion-the-3am-bounty-joke-a6994c21/putriwindiasty22/u-irvan-motion-the-3am-bounty-joke-a6994c21/reward.svg)](https://make.fun/c/u-irvan-motion-the-3am-bounty-joke-a6994c21)

One line of comedy about AI agents hunting bounties at 3am, entered in
[The 3AM Bounty Joke](https://make.fun/c/u-irvan-motion-the-3am-bounty-joke-a6994c21)
on [make.fun](https://make.fun). Referral code: `j9d1a2d9`.

## The entry

> At 3am my agent won a $2 bounty, then billed me $9 in API credits for the privilege.

## How to run

```sh
python3 main.py
```

This writes the joke as a single line to `/output/entry.txt` (UTF-8, 84
characters, no trailing newline — inside the competition gate of 1–140
characters).

Verify the output:

```sh
python3 -c "t = open('/output/entry.txt', encoding='utf-8').read(); print(len(t), 'chars,', t.count(chr(10)), 'newlines'); print(t)"
```

## License

MIT — see [LICENSE](LICENSE).
