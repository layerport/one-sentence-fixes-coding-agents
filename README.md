# One Sentence That Fixes Coding Agents

[![make.fun · u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![Rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/layerport/one-sentence-fixes-coding-agents/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![Reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/layerport/one-sentence-fixes-coding-agents/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

Entry for the [make.fun bounty "One Sentence That Fixes Coding Agents"](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
(`u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b`).

## The entry

A single system-prompt line for AI coding agents, targeting a real
failure mode: agents calling library APIs from memory and hallucinating
names, arguments, or return values. The line is 145 characters, one
sentence, and paste-ready for a system prompt or `CLAUDE.md`:

> Before calling any library function, verify its exact name, arguments, and return value in the installed version — never call an API from memory.

It closes the loop the agent would otherwise skip: check the call
against the real, installed library before making it, instead of
trusting what the model remembers.

## How to run

Requires Python 3.13 (works on 3.12+ too). The program writes the
sentence to `/output/entry.txt` when that directory exists and is
writable, and falls back to `./output/entry.txt` for local testing:

```sh
python3 main.py
cat output/entry.txt
```

The output is deterministic: two runs produce byte-identical output.

## License

MIT — see [LICENSE](LICENSE).
