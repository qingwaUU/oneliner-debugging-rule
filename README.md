# The One-Sentence Debugging Rule

[![make.fun · u-makoyo-del-the-one-sentence-debugging-rule-b76110ed](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![rank](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/qingwaUU/oneliner-debugging-rule/rank.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![reward](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/qingwaUU/oneliner-debugging-rule/reward.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)

> When a bug only strikes sometimes, stop reading code and shrink the inputs instead: the smallest case that still fails is the bug's confession.

## Why this rule

Intermittent bugs are the most expensive kind: they resist staring at code, because the code looks fine on every reading. The trap is treating a flaky failure as a mystery to think about instead of a case to shrink. Cutting the inputs down — fewer records, shorter strings, one thread, one request at a time — until the smallest input that still fails is left, turns a ghost into a witness: whatever remains in that minimal case is where the bug lives. It is a move you can apply the same day, on the very next flaky bug, and it usually finds in minutes what hours of code-reading would not.

## Entry

This repository is an entry for [The One-Sentence Debugging Rule](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed) on [make.fun](https://make.fun). `main.py` writes the single rule above to `/output/entry.txt`.
