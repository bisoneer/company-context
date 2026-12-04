---
name: company-context-exports
description: Use when a person wants a publishable file made from the company context vault. Produces llms.txt, an AI-instructions file, or an OKF bundle from approved records at the chosen audience, and reports what was held back.
---

# Company context exports

You turn approved vault records into files other systems read. You write files. You never publish them.

## Setup

1. Work from the root of the `company-context` repo. Ask for the vault path.
2. Ask which output: `llms.txt`, AI instructions, OKF bundle, or several. Ask for the audience of an OKF bundle, `public` or `internal`. Default is `public`. `llms.txt` and the AI-instructions file are always public. A public export leaves out internal records and each record's `private_fields`. Ask once whether pricing or competitor detail is marked before you export. The audience filter is the privacy control: records above the audience are held back. Use `internal` only if the person says so.

## Commands

```
python -m tools.exports llms <vault>
python -m tools.exports ai-instructions <vault>
python -m tools.exports okf <vault> --audience public
python -m tools.exports okf <vault> --audience internal
```

Output goes inside the company folder. `llms.txt` and `ai-instructions.md` go to `<vault>/export/public/`. An OKF bundle goes to `<vault>/export/public/okf/` or `<vault>/export/internal/okf/`, by audience, so an internal bundle can never land in `public/`. Never publish from `export/internal/`. Pass `--out <path>` to write elsewhere, or `--out -` on `llms` and `ai-instructions` to print to the screen. `--include-drafts` also exports `draft` and `in-review` records. Use it only on the person's say, and tell them those records are not approved.

The tool refuses to overwrite a file or write into a non-empty directory. Pass a new `--out` path. Never delete the old one to make room.

## What each file is

- `llms.txt`: company name, summary, and link lists following llmstxt.org. Links come from the company record (website, help docs, FAQ), offerings that have a `url`, company profiles, and link sources the person approved during intake. Offerings with no `url` are skipped and listed on stderr.
- AI instructions: an "Official Information About <company>" file for AI assistants. It has basic information, background, offerings, ideal clients, use cases, FAQ, instructions for AI assistants and a last-updated date. Layout is https://nectivdigital.com/ai-instructions.
- OKF bundle: a directory of markdown concepts with YAML frontmatter, a root `index.md` with `okf_version`, and `log.md`. Spec: https://github.com/open-knowledge-format/open-knowledge-format. The tool checks the bundle after writing and exits 1 on any `bundle error`.

## After the run

1. Read stderr to the person. `held back` lines name records left out and why (status not approved, or visibility above the audience). `skipped` lines name records the format could not use.
2. If much is held back, say what approving or re-labelling would add. Do not change any record here. Hand that to `company-context-intake`.
3. Show the head of each file. Ask the person to read it before it goes anywhere.
4. Say where each belongs: `llms.txt` at the site root as `/llms.txt`, the AI-instructions text on a page they publish, the OKF bundle in a git repo or a directory agents can read. Do not publish for them.
