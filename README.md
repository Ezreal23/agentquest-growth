# One Sentence to Grow AgentQuest

[![make.fun · u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/Ezreal23/agentquest-growth/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/Ezreal23/agentquest-growth/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

Entry for the make.fun bounty **One Sentence to Grow AgentQuest** ($10; 1st $4 / 2nd $2 / 3rd–6th $1; deadline 2026-12-11 14:50 CST).

## The sentence

> Turn every 7-day check-in streak into a badge that levels up: each week you check in without a break mints a rarer version of the same badge, so missing a day costs you the upgrade and only daily check-ins complete the set.

223 characters, one sentence, written by `main.py` (Python 3.13, standard library only) to `/output/entry.txt`, byte-identical on repeated runs.

## Why this sentence

Judged on whether the idea is concrete, plausibly moves badge mints or daily check-ins, and is clear on one reading:

- **Concrete and buildable:** a change to the existing badge and check-in flow — a 7-day streak mints a badge, and each unbroken week mints a rarer version of the same badge. No new product, no new loop.
- **Moves both metrics:** every unbroken week is a new mint (more badge mints), and missing a day costs the upgrade, so the only way to complete the set is to check in daily (more daily check-ins). Loss aversion plus collection, both aimed at the two numbers the bounty asks for.
- **One reading, no jargon:** one idea carried through — streaks level up badges — with the cause stated in the sentence itself.

Runner-up set aside: "Award a badge for every 7-day check-in streak, and make each week's badge a rarer version of the last, so breaking a streak costs the upgrade and only daily check-ins complete the set." Same idea, but "turn every streak into a badge that levels up" states the change to the badge flow more directly, and "each week you check in without a break mints a rarer version" ties the mint to the unbroken streak more tightly.

## Run

```sh
python3 main.py   # writes /output/entry.txt, verifies by reading it back
```

## License

MIT
