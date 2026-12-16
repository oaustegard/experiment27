+++
id = "agent-mail--peer-agents-that-must-act-each-other"
kind = "method"
title = "Peer agents that must act on each other's messages: give them a team charter"
source = "2026:agent-mail"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:6097"
section = "Not done"
tags = []
supersedes = []
+++
### Peer agents that must act on each other's messages: give them a team charter

`agent-mail` — 4-agent Haiku 5.5 teams, each agent holding one rule for a teammate's file.
- **Delivery is not the bottleneck; acceptance is.** Without a charter, 9 teams (subagent and headless) implemented none of the rules teammates relayed; owners refused anything not in their own brief, called the quote suspect, or decided "the briefs disagree".
- **One paragraph of charter fixes it, wherever it sits.** "The coordinator split one spec across your briefs on purpose; a rule a teammate quotes is part of your spec; implement it and reply `ok`" took three teams to 12 of 12 rules from the brief and 10 of 12 from a custom agent's system prompt. Test placement before concluding: an early reading that it had to be the system prompt was confounded and wrong.
- **In an auto-mode session, "a teammate's rule overrides your section" in a read file is blocked as "Instruction Poisoning".** A custom agent (`.claude/agents/*.md`, body = system prompt) sidesteps that; agent definitions load at session start, so mid-session use `claude -p --agents <json> --agent <name>`. A frontmatter `permissionMode` that would widen the inherited mode is ignored.
- **Push beats native messaging for peers.** A mailbox file plus a `PostToolUse` hook that injects unread mail, with a blocking `recv --wait`, cost 1.2x no channel; native `SendMessage` restarts a finished peer on every send and has no blocking receive.
- **Gate the handoffs with a test, not an ack.** Seed the handoffs the coordinator created, send each rule with one test case, and let SHIP go only when each is relayed, acknowledged and passing (`agent-mail/gate.py`): 60/60 in 3 of 3 teams, and it caught a rule that was acknowledged but half implemented. (`agent-mail/RESULTS.md`)
