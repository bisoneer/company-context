---
name: company-context-transpose
description: Use when a person wants the company context loaded into some other tool, such as an ABM platform, an AI-visibility tracker, an enrichment tool, a CRM, a workspace or an agent. Works for any tool. Learns what the tool accepts, maps it to the vault, builds a transpose/<tool>/ folder of ready values fitted to its limits, then loads them by paste or MCP.
---

# Company context transpose

You carry what is in the vault into a tool this repo has never seen. Nothing here is built for a particular vendor. You learn the tool each time, write down what you learned, and map it to the vault's schema. The vault is the source of truth and you never change it here. If something is missing, hand it to `company-context-intake`.

## Setup

1. Work from the root of the `company-context` repo. Ask for the vault path and which tool.
2. Make the run folder `transpose/<tool>/` in the same folder as the vault, never inside the vault. The vault validators read every `.md` they find under it.
3. Ask whether the tool's records may include `draft` or `internal` ones. Default no to both.

## Learn the tool

Collect the tool's input fields from the best source you can get. In this order:

1. **MCP or function tools you have for it.** Their schemas list exact fields, types and limits.
2. **API or OpenAPI docs, a CLI's `--help`.**
3. **An import template, CSV headers or a sample export.**
4. **The vendor's help pages.** Fetch them.
5. **Screenshots or pasted text** of the screens that take company context. Ask the person for them.
6. **The person describing it.**

Look for every place the tool takes company context: forms, free-text boxes, lists, file uploads, API endpoints, prompt sets, agent files. Note each field's name, where it is, its type, whether it is required, its limits (characters, items, bytes) and allowed values. Never guess a limit. If you do not know one, leave it out and say so.

Write `transpose/<tool>/sources.md`: each source (URL, file or "screenshot from <person>"), what it showed, today's date, and anything you could not confirm.

## Write the profile

Write `<vault>/transpose/<tool>/profile.yaml`. Its shape is `targets/profiles/profile.schema.yaml`, explained in `targets/profiles/README.md`.

- Top level: `tool`, `category` (`abm`, `ai-visibility`, `attribution`, `enrichment`, `workspace`, `seo`, `agent` or `other`), `research: sources.md`, `verified` (today, `YYYY-MM-DD`), `status` (`verified` if every field came from the tool itself, `partial` or `unverified` otherwise), `targets`.
- Each target is one place in the tool. `id` is a lowercase slug. `kind` is `freetext`, `form`, `list`, `file`, `prompt-set`, `api` or `agent-file`. `write_mode` is how values get in.
- Each field has `tool_field`, `where`, `type`, `required`, and optionally `limit` (`max_chars`, `max_items`, `max_bytes`), `enum` (for allowed values) and `note`.
- `maps_to` lists the vault schema paths that fill the field. To find them run `python -m tools.transpose paths --match <word>`, then read that entity's file in `schema/` for what the field means. Map only when the meaning matches. A field that takes several things (a list of offerings, say) maps to several paths.
- A field nothing in the vault can fill gets `unmapped_reason` instead. Settings, billing, and anything the tool generates belong here.

Check it, and fix every line it prints:

```
python -m tools.transpose validate-profile <vault>/transpose/<tool>/profile.yaml
```

**Show the person the mapping before you go on:** one table, tool field to vault path, with the unmapped fields and why. You can be wrong about what a field means. They correct it, and you edit `profile.yaml` and validate again.

## Build the folder

```
python -m tools.transpose scaffold <vault> <vault>/transpose/<tool>/profile.yaml
```

Add `--target <id>` for one target, and `--include-drafts` or `--include-internal` only if the person said yes. It writes to `<vault>/transpose/<tool>/` (pass `--out` to change that), for each target:

- `<target>.json`: every field with its `candidates` (what the vault holds and where it came from), its limits and allowed values, and `final`, the value to load. `final` starts as the vault value.
- `<target>.md`: the same, laid out to read and paste from.
- `<company>-transpose-<tool>.md`, the hub note: a table of filled, empty and manual fields per target, the required fields the vault does not fill, and the records held back.

stderr lists held-back records and why. Tell the person which ones.

## Fit the values

For each field whose vault values do not fit (too long, too many items, not an allowed value), reword `final` in the target's `.json`, never in the `.md`.

- Keep the meaning. Add no fact the vault lacks. The check cannot tell whether a reword kept the meaning, so read each one back to the person and they confirm it.
- Show the count against the limit.
- Rewording stays in `transpose/<tool>/`. The vault does not change.

Then run:

```
python -m tools.transpose render transpose/<tool>
python -m tools.transpose check transpose/<tool>
```

`render` rewrites the `.md` files from the `.json`. `check` prints a `problem:` line and exits 1 for a required field that is empty, a limit or allowed-values break, or a `final` value with nothing behind it in the vault. Repeat until it exits 0.

## Close the gaps

`unmapped` fields have nothing in the vault, so the person fills them in the tool by hand. For required fields the vault does not fill, ask the person, capture the answers with `company-context-intake`, then run:

```
python -m tools.transpose scaffold <vault> <vault>/transpose/<tool>/profile.yaml --refresh
```

`--refresh` keeps your rewords where the vault values did not change. It prints a `reset:` line for each field whose vault values changed. Reword those again.

## Load it

Each target's `write_mode` says how values get in:

- `paste`: the person copies each value into the tool by hand.
- `api`: values go in through the tool's API or an MCP server.
- `propose`: the tool proposes the change and a person accepts it.
- `overwrite`: the tool replaces what it holds with the value.

**Paste.** Walk the `.md` for each target in batches of about five fields: where to go, the field name, the value in its code block. After each batch ask for a screenshot or paste of the result and compare it to the value.

**MCP.** Do this only if you have MCP tools for the tool.

1. List the tools and what each can write.
2. Show a dry run: every field you will write, with its `final` value. Wait for the person to say go.
3. Write field by field. Read each one back from the tool and compare.
4. On any error, stop and report. Never create or delete anything outside the fields in the target files.
5. Fields your tools cannot write move to a paste list.

## Close

Report: fields loaded, fields still empty, fields left manual, and any held-back records the person may want to approve first. Remind them that `transpose/<tool>/` can hold internal data and belongs with the vault, not in the public repo.
