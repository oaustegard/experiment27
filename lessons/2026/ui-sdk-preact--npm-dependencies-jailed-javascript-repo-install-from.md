+++
id = "ui-sdk-preact--npm-dependencies-jailed-javascript-repo-install-from"
kind = "gotcha"
title = "npm dependencies for a jailed JavaScript repo: install from a manifests-only copy, then copy `node_modules` in"
source = "2026:ui-sdk-preact"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:878"
section = "Environment gotchas (this container)"
tags = []
supersedes = []
+++
- **npm dependencies for a jailed JavaScript repo: install from a manifests-only copy, then copy `node_modules` in.**
  `scripts/guard_jail_route.py` refuses `pnpm`, `node`, `timeout` and shell loops on any command that names
  `/tmp/jail/`, and the jail has no network. Copy only the `package.json` files, the lockfile, the workspace file
  and `patches/` to a directory outside the jail, run `pnpm install --ignore-scripts --frozen-lockfile` there (no
  repo code runs), tar the `node_modules` directories into the checkout, then run the dev server and Playwright
  together in one `jail.sh` call, since each call gets its own network namespace. (`ui-sdk-preact/README.md`)
