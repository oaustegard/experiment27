+++
id = "general--curl-https-claude-ai-returns-cloudflare-challenge"
kind = "gotcha"
title = "`curl https://claude.ai/...` returns the Cloudflare challenge page, and its headers are not the app's"
source = "2026"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:795"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **`curl https://claude.ai/...` returns the Cloudflare challenge page, and its headers are not the app's.** It
  answered 403 with `Cross-Origin-Opener-Policy: same-origin` and a strict CSP. The app has kept popup handles: the
  claude.ai pruner bookmarklet (`claude_pruner.js` in oaustegard/bookmarklets) opens a popup and posts to it, and
  that file was last changed 2026-12-01. Don't infer claude.ai's opener or CSP policy from curl. gemini.google.com
  answers curl with its real headers: COOP `same-origin-allow-popups` (popup handles survive), a nonce-based CSP
  (which likely blocks `javascript:` bookmarklets in Chrome; a DevTools console paste still runs) and
  `require-trusted-types-for 'script'` (injected UI must use `createElement`/`textContent`, not `innerHTML`).
