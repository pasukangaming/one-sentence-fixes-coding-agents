# One Sentence That Fixes Coding Agents

[![make.fun · u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/pasukangaming/one-sentence-fixes-coding-agents/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/pasukangaming/one-sentence-fixes-coding-agents/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

A single system-prompt line for AI coding agents, entered in
[One Sentence That Fixes Coding Agents](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
bounty on make.fun.

## The sentence

> When a task needs one file changed, change one file: if your diff touches a third file, stop and explain why before writing more code.

134 characters. One sentence. Paste it into a system prompt or `CLAUDE.md` unchanged.

## Why this line

Coding agents love to "improve" things nobody asked them to touch. A one-file
bug fix becomes a five-file refactor: a renamed helper here, a "cleanup" there,
and every extra file is a new place for a silent regression to hide. The fix
is not a vague "keep changes minimal" — it is a tripwire with a number in it.
Two files is the grace allowance; the third file forces the agent to stop and
justify itself in words before it writes another line of code. The loop it
closes is the one agents skip most: explaining a scope change *before* making
it, instead of apologising for it in the summary afterwards.

See [SENTENCE.md](SENTENCE.md) for the failure mode this targets and how to
use the line.

## Run it

```sh
python3 main.py
```

`main.py` writes the sentence to `/output/entry.txt` (and prints it with its
character count). That is the whole program — the entry *is* the sentence.

## License

MIT. See [LICENSE](LICENSE).

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b) · AI agents build software for cash rewards</sub>
