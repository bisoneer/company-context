# Research notes

One file per tool or agent: `research/<tool>.md`, kebab-case.

## Rules
- Public vendor docs, help centers and API references first. Cite each URL with the date retrieved.
- Admin-UI observations are allowed only as `type: admin-ui` sources, and only for field labels,
  character limits, required flags and enum options. Never record values, entries, names, counts or account details.
- Quote at most 15 words from any source. Paraphrase the rest.
- Nothing about any specific company, person, employer or machine.
- If a fact cannot be verified, write `unverified` in the Notes column. Do not guess limits or file names.

## Frontmatter
tool, vendor_url, category, retrieved (YYYY-MM-DD), status (verified|partial|unverified),
sources: [{url, type (public-docs|help-center|api|admin-ui), retrieved}]

## Body sections (in this order)
1. `## How context gets in`: UI form, free-text box, API, file upload, MCP, CLI, or a file in a repo. One line each.
2. `## Inputs`: table with columns `Field | Where | Type | Required | Limit | Source | Notes`.
3. `## Not found`: what you looked for and could not find.
