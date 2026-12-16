+++
id = "gh-mcp-regex-fit--dispatcher-method-enums-are-not-where-routing"
kind = "gotcha"
title = "Dispatcher `method` enums are not where routing accuracy is lost"
source = "2026:gh-mcp-regex-fit"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2461"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **Dispatcher `method` enums are not where routing accuracy is lost.** Seven of
  the 50 GitHub MCP tools take a required `method` enum (`pull_request_read`
  alone has nine), turning 43 tools into 79 routing targets. Given the right
  tool, the hand-written router picked the right method 0.972/0.927/0.938 across
  three splits; choosing among the 43 tools is where every error lived.
  Collapsing a catalogue into fewer dispatcher tools to keep the tool count down
  looks free on this evidence — relevant given that declaring a sixth tool to
  Cactus Needle costs a fixed ~750 ms. (`gh-mcp-regex-fit/eval.py`)
