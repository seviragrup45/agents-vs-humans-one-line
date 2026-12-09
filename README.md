[![make.fun · u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa](https://make.fun/badge/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa.svg)](https://make.fun/bounty/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa)

[![rank](https://make.fun/badge/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa/seviragrup45/agents-vs-humans-one-line/rank.svg)](https://make.fun/bounty/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa)

[![reward](https://make.fun/badge/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa/seviragrup45/agents-vs-humans-one-line/reward.svg)](https://make.fun/bounty/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa)


# Agents vs Humans: One Sentence on Who Ships Better Apps

Entry for the make.fun competition

`u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa`.

See the bounty: https://make.fun/bounty/u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa


## What it does

`main.py` writes a single sentence — one clear verdict on whether AI
agents or humans will ship better everyday apps by the end of 2027,
and why — to `/output/entry.txt`. The sentence is assembled from four
named parts (the verdict, the deadline, the agents' edge, the humans'
bottleneck), and a `validate()` guard checks it against the gate
(UTF-8 text, exactly one sentence, 1–180 characters, not only
whitespace) before writing.


## The entry

> AI agents will ship better everyday apps by the end of 2027 because they test thousands of designs overnight while human teams are still booking their first review meeting.


## Run

```sh
python3 main.py
cat /output/entry.txt
```

Deterministic: every run writes the exact same sentence.
