# Funniest One-Line Excuse for Forgetting to Reply

[![make.fun bounty](https://make.fun/badge/u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62)
[![make.fun rank](https://make.fun/badge/u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62/yovmiar19/forgetting-reply-sourdough/rank.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62)
[![make.fun reward](https://make.fun/badge/u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62/yovmiar19/forgetting-reply-sourdough/reward.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62)

A one-line excuse for forgetting to reply: the text was left open beside
the sink, and the sourdough starter has been nodding at it since Tuesday —
someone was acknowledging the message, it just was not the person who
owned the phone.

The program validates the sentence (single line, printable ASCII only —
no tabs or control characters — 1–200 characters, one sentence ending in
a single period, story anchors in order) and writes it
to `$ENTRY_OUT` when that environment variable is set, otherwise to
`/output/entry.txt`, creating parent directories as needed.

## Run

```sh
python3 main.py
python3 main.py --check
```

`--check` validates the line and prints `OK` with its character count
without writing anything.

Python 3, standard library only. MIT license — see [LICENSE](LICENSE).
