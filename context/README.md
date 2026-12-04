# context

Placeholder for what a built company looks like. `company-name/` is the shape of one company's folder, and every folder in it holds a hub note named `company-name-<folder>.md`. A real build copies it with `python -m tools.scaffold context/<company-slug>`. Each company gets its own folder, and everything built for it lives inside: records, raw sources, its shared procedures in `skills/`, tool outputs in `transpose/` and exports in `export/`.

The slug is in every hub name, so several companies can share one Obsidian vault and every `[[link]]` still resolves.

This repo is structure only. It holds no company data.

```
context/<company-slug>/
  <slug>-context.md           top hub: links to everything below
  sources/                    raw/ holds files as received, src-*.md notes record where each came from
  context-tier-1/             company, icps, offerings, personas
  context-tier-2/             competitors, glossary, positioning, stats, voice, offers, rules and the like
  context-tier-3/             quotes, faqs, reports, initiatives, messaging-assets, visual-identity and the like
  skills/<dept>/<skill>/      shared procedures by department (sales, marketing, customer-success), one SKILL.md per skill
  transpose/<tool>/           this company's values fitted to one tool
  export/public/              llms.txt, ai-instructions.md, okf/
  export/internal/            okf/
```
