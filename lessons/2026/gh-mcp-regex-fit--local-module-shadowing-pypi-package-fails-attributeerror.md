+++
id = "gh-mcp-regex-fit--local-module-shadowing-pypi-package-fails-attributeerror"
kind = "gotcha"
title = "A local module shadowing a PyPI package fails as `AttributeError`, not `ImportError`, so dependency guards do not catch it"
source = "2026:gh-mcp-regex-fit"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:2532"
section = "Numerical / ML gotchas"
tags = []
supersedes = []
+++
- **A local module shadowing a PyPI package fails as `AttributeError`, not
  `ImportError`, so dependency guards do not catch it.** spaCy's dependency chain
  imports a package named `catalogue`; a `catalogue.py` in the working directory
  shadows it and `import spacy` dies with "module 'catalogue' has no attribute
  'create'", which reads like a broken spaCy rather than a name collision. Guard
  optional-arm imports with `except Exception`, and hide the directory plus swap
  `sys.modules` around the third-party import if a rename is not possible.
  (`gh-mcp-regex-fit/spacy_arms.py`, `arms.py`)
