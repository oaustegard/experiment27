+++
id = "haiku-swarm-poc--claude-p-metered-model-call-1-4k"
kind = "gotcha"
title = "`claude -p` as a metered model call: ~1.4K harness tokens per call, 1-hour cache writes, no way to switch Haiku's thinking off"
source = "2026:haiku-swarm-poc"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:860"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **`claude -p` as a metered model call: ~1.4K harness tokens per call, 1-hour cache writes, no way to switch Haiku's
  thinking off.** Even with `--tools "" --strict-mcp-config --setting-sources "" --disable-slash-commands
  --exclude-dynamic-system-prompt-sections --system-prompt-file`, each call carries about 550 cached and 810
  freshly written tokens of the CLI's own. The CLI writes prompt cache at the 1-hour rate (2x input); set
  `FORCE_PROMPT_CACHING_5M=1` (or `CLAUDE_CODE_PROMPT_CACHE_TTL=5m`) for calls seconds apart, at 1.25x. Haiku 5.5
  thinks adaptively: `MAX_THINKING_TOKENS=0` and `alwaysThinkingEnabled: false` are ignored, and an output cap
  below the model's need fails the call while billing it. `--output-format stream-json --verbose` carries a
  `rate_limit_event` with five-hour and seven-day utilisation, enough to schedule runs around the usage window.
  (`haiku-swarm-poc/gateway.py`)
