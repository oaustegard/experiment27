+++
id = "long-horizon-execution--planting-model-s-own-past-turns-claude"
kind = "method"
title = "Planting a model's own past turns with `claude -p`: no API key needed"
source = "2026:long-horizon-execution"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:6117"
section = "Not done"
tags = []
supersedes = []
+++
### Planting a model's own past turns with `claude -p`: no API key needed

From `long-horizon-execution` (2026-10-16).

- **Write the session file, then resume it.** Run one real `claude -p --session-id <uuid>` to get a template under `~/.claude/projects/<cwd with non-alphanumerics as "-">/<sid>.jsonl`. Copy its first `type: user` and `type: assistant` records, rebuild the `uuid`/`parentUuid` chain with fresh ids, set `message.content` (assistant: `[{"type":"text","text":...}]`), write `<new sid>.jsonl`, and `claude -p "<next turn>" --resume <new sid>` from the same cwd. The model treats the planted turns as its own: asked to quote its previous answers, it quoted them verbatim. Runner: `long-horizon-execution/self-conditioning/run.py`.
- **Thinking control.** `MAX_THINKING_TOKENS=0` did not stop Haiku 5.5 thinking. `--effort low` sometimes gives 0 thinking tokens, but Haiku still thinks at low effort on most calls. Log `usage.output_tokens_details.thinking_tokens` per call and analyse by actual thinking, not by the flag.
- **Minimal context.** `--system-prompt <own> --tools "" --strict-mcp-config --setting-sources ""` and stdin from `/dev/null` (otherwise a 3 s stdin wait and a warning) gives ~1.5k tokens of context, ~$0.001 per Haiku call with 100 planted turns.
- **Classify misses before reading a rate.** With corrupted history there are two different wrong answers: a slip, and a repair (the model recomputes the true state and ignores its history). Turn accuracy scores both as misses. On Haiku 5.5 at high effort, 6 of 7 misses were repairs.
- **Gemini 3.x thinking budget 0 means "minimal", not "none".** The model allots its own thinking (0 to 2.9k tokens on the same task), and the 0-thinking run was the wrong one.
