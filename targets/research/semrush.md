---
tool: Semrush AI Visibility
vendor_url: https://www.semrush.com
category: ai-visibility
retrieved: 2026-12-02
status: partial
sources:
  - url: https://www.semrush.com/kb/1496-ai-visibility-toolkit
    type: help-center
    retrieved: 2026-12-02
  - url: https://www.semrush.com/kb/1568-tracking-ai-visibility-and-rankings-using-ai-toolkit
    type: help-center
    retrieved: 2026-12-02
  - url: https://www.semrush.com/kb/1598-competitor-research-report
    type: help-center
    retrieved: 2026-12-02
  - url: https://www.semrush.com/kb/1626-ai-visibility-features
    type: help-center
    retrieved: 2026-12-02
  - url: https://developer.semrush.com/api/basics/semrush-mcp
    type: api
    retrieved: 2026-12-02
---

# Semrush AI Visibility

Semrush has no company-context store. The AI Visibility Toolkit takes a domain, a location and a competitor set, then generates its own branded and non-branded prompts and tracks answers weekly. The MCP server is read-only. Like Ahrefs Brand Radar, whatever the user knows about the business has to be re-entered per project.

Admin-UI screens and exports were not provided for Semrush. This note is public docs only.

## How context gets in

- Project: created with a domain. Semrush generates synthetic prompts from the domain and location.
- Competitor set: auto-filled with top competitors, then edited. Competitor Research takes a domain plus up to four competitors. The Visibility report benchmarks up to nine.
- Prompt tracking: prompts chosen in Prompt Research or Competitor Research are sent to a tracking campaign with the "Monitor all Prompts" button. Daily updates after that.
- MCP server: official apps in ChatGPT, Claude, Copilot and Perplexity, plus a configurable endpoint for Claude Code, Cursor, VS Code and Gemini. OAuth by default, API key for clients without OAuth. Read-only against the Projects API.
- API units: MCP requests consume the same units as direct API calls.

## Inputs

| Field | Where | Type | Required | Limit | Source | Notes |
|---|---|---|---|---|---|---|
| Domain | Project, Competitor Research | url | yes | one primary | help-center | |
| Location | Project | enum | unverified | none stated | help-center | Used when generating prompts |
| Competitor domains | Competitor Research | list | no | 4 | help-center | Semrush suggests some |
| Competitor domains | Visibility report | list | no | 9 | help-center | Auto-added by default |
| Topic or product category | Prompt Research | text | yes | none stated | help-center | Starting point for discovery |
| Tracked prompts | Prompt Tracking | list | no | none stated | help-center | Added from research reports |
| MCP authentication | MCP setup | OAuth or API key | yes | n/a | api | Operational |

## Not found

- Any description, audience, offering or voice fields.
- Entity name variations or alias lists for the brand.
- Limits on tracked prompts.
- A write path for project settings. The MCP server cannot create projects or modify settings.
- Admin-UI screens for these settings.
