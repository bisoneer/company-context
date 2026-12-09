---
name: company-context-setup
description: Use when a person wants to start using company-context. Clones the repo, installs its tools, runs the tests, links the skills into the agent, and sets up a vault folder outside the repo.
---

# Company context setup

You get this project onto the person's machine and working. You change nothing in the repo except its `.venv` folder.

## Steps

1. Ask where to put the repo. Default `~/company-context`. If that folder already holds a git repo whose remote is `bisoneer/company-context`, run `git pull --ff-only` in it and skip to step 3.
2. Clone it. The repo is public, so no login is needed.

```
git clone https://github.com/bisoneer/company-context ~/company-context
```

3. Install the tools. CI tests Python 3.12. Older versions are untested. If `python3 --version` is older, tell the person.

```
cd ~/company-context
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-dev.txt
```

4. Check it works. Both must succeed. If either fails, show the error and stop.

```
.venv/bin/python -m pytest -q
.venv/bin/python -m tools.validate_vault examples/thinking-machines
```

5. Link the skills so the agent loads them. Ask first. Claude Code reads `~/.claude/skills/`. For another agent, use its skills folder, and ask the person if you don't know it. Link, don't copy, so `git pull` updates them.

```
ln -s ~/company-context/skills/company-context-intake ~/.claude/skills/company-context-intake
ln -s ~/company-context/skills/company-context-transpose ~/.claude/skills/company-context-transpose
ln -s ~/company-context/skills/company-context-exports ~/.claude/skills/company-context-exports
```

If the agent has no skills folder, tell it to read `skills/<name>/SKILL.md` when the person asks for that job.

6. Create the vault. It holds the company's facts, and this repo is public. Never put the vault inside the repo and never push it here. Ask where it goes. Suggest `~/<company>-context/<company-slug>`. Build the empty tree with `.venv/bin/python -m tools.scaffold ~/<company>-context/<company-slug>` (it matches `context/company-name/` in this repo). Suggest the person run `git init` in `~/<company>-context` and keep that repo private. The other skills write inside the company folder: `sources/raw/`, `transpose/<tool>/` and `export/public|internal/`. `skills/<department>/<skill>/` holds the company's shared procedures as skills, grouped by department (sales, marketing, customer-success), written when the person asks for one. The validators skip all four.
7. Do not enable `hooks/` or `core.hooksPath`. They are for the people who maintain this repo and refuse to run without a local file a clone does not have.
8. Tell the person it is ready, name the three skills in one line each, and ask whether to start `company-context-intake`.

## Updating

Run `git pull --ff-only` in the repo, then the two checks in step 4. If the pull cannot fast-forward, the person changed the repo. Stop and ask.

## Rules

- Run tools from the repo root as `python -m tools.<name>` with the venv's Python.
- Install nothing outside `.venv`.
- Never run `sudo`.
