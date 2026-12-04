# context

Placeholder for the context a company builds with this repo. `company-name/` shows the shape of one company's folder. A real build makes its own copy, one folder per company, with `python -m tools.scaffold context/<company-slug>`.

This repo is structure only. It holds no company data, and a built vault stays out of the repo.

```
context/<company-slug>/
  sources/            raw files from intake in raw/, one src-*.md note per file or link
  context-tier-1/     company, icps, offerings, personas
  context-tier-2/     competitors, glossary, positioning, stats, voice, offers, rules and the like
  context-tier-3/     quotes, faqs, reports, initiatives, messaging-assets, visual-identity and the like
  transpose/<tool>/   one folder per tool the context is fitted to
  export/public/      okf/, llms.txt, ai-instructions.md for the public
  export/internal/    the same, for internal use only
```
