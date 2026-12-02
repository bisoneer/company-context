---
tool: Profound
vendor_url: https://www.tryprofound.com
category: ai-visibility
retrieved: 2026-12-02
status: partial
sources:
  - url: https://docs.tryprofound.com/context-manager/about
    type: public-docs
    retrieved: 2026-12-02
  - url: https://docs.tryprofound.com/context-manager/getting-started
    type: public-docs
    retrieved: 2026-12-02
  - url: https://docs.tryprofound.com/context-manager/knowledge-bases-and-brand-kits
    type: public-docs
    retrieved: 2026-12-02
  - url: https://docs.tryprofound.com/context-manager/manage-brand-kits
    type: public-docs
    retrieved: 2026-12-02
  - url: https://docs.tryprofound.com/context-manager/using-with-workflows
    type: public-docs
    retrieved: 2026-12-02
  - url: https://docs.tryprofound.com/answer-engine-insights/personas
    type: public-docs
    retrieved: 2026-12-02
  - url: https://docs.tryprofound.com/answer-engine-insights/prompt-designer
    type: public-docs
    retrieved: 2026-12-02
  - url: https://docs.tryprofound.com/agents/building-blocks-of-agent
    type: public-docs
    retrieved: 2026-12-02
  - url: https://docs.tryprofound.com/llms-full.txt
    type: public-docs
    retrieved: 2026-12-02
---

# Profound

Profound tracks how brands appear in AI answer engines. Its Context Manager holds brand context. Most of that context is generated: Profound distills uploaded sources, synced data and website analysis into six knowledge records, and the user reviews and corrects them. User edits outrank every other source. Brand context is scoped per category, so each category keeps its own records.

## How context gets in

- Brand Kit: enter a landing-page URL. Profound generates the brand identity and the user edits the text fields.
- Knowledge Base: upload documents, scrape pages, crawl a sitemap, or import from Notion and Google Drive. Auto-sync is off by default. Uploads reach the knowledge records in about 5 minutes.
- Synced data: Slack, email and call-recording sources, each with an opt-in "context ingestion" toggle. Set up with the vendor team.
- Identified gaps: Profound asks one question at a time in chat and applies the answers to the matching record.
- Direct edits: any section of a knowledge record can be corrected in place.
- Personal Context: memories per user, separate from brand context.
- Skills: reusable instruction files uploaded as `.zip` or `.skill` archives, shared across the organization.
- Prompt Designer: topics and prompts by CSV, generator or manual entry. This is tracking configuration, not brand context.
- Agents and Workflows can read Brand Kit fields one at a time through a retrieval node.

## Inputs

| Field | Where | Type | Required | Limit | Source | Notes |
|---|---|---|---|---|---|---|
| Company record | Context Manager > Brand Context | generated text | no | none stated | public-docs (about) | Generated and editable |
| Audience record | Context Manager > Brand Context | generated text | no | none stated | public-docs (about) | Replaces the legacy Audience Segments feature |
| Competitor record | Context Manager > Brand Context | generated text | no | none stated | public-docs (about) | |
| Offerings record | Context Manager > Brand Context | generated text | no | none stated | public-docs (about) | |
| Strategy record | Context Manager > Brand Context | generated text | no | none stated | public-docs (about) | |
| Execution record | Context Manager > Brand Context | generated text | no | none stated | public-docs (about) | Records capture voice, approved claims, do and don't rules |
| Brand Kit source URL | Brand Kits | url | yes | none stated | public-docs (brand kits) | Landing page that seeds the kit |
| About the brand | Brand Kit > Brand Information | text | no | none stated | public-docs (brand kits) | Mission, values, character |
| Ideal customer profile | Brand Kit > Brand Information | text | no | none stated | public-docs (brand kits) | Summary of target customer traits |
| Competitors | Brand Kit > Brand Information | list | no | none stated | public-docs (brand kits) | Main competitors |
| Brand point of view | Brand Kit > Brand Information | text | no | none stated | public-docs (brand kits) | Perspective and stance |
| Author persona | Brand Kit > Writing Style | text | no | none stated | public-docs (brand kits) | The character the brand writes as |
| Tone of voice | Brand Kit > Writing Style | text | no | none stated | public-docs (brand kits) | |
| Writing rules | Brand Kit > Writing Style | text | no | none stated | public-docs (brand kits) | |
| Writing sample | Brand Kit > Writing Sample | text | no | none stated | public-docs (brand kits) | Extracted from the site and analyzed |
| Knowledge Base files | Knowledge Base | file upload | no | 100 MB per file | public-docs (FAQ) | PDF, Markdown, plain text, CSV, Word, Excel. Parsed to raw text |
| Persona name | AEI > Personas | text | yes | 50 characters | public-docs (personas) | Scoped to a category |
| Persona gender, age range | AEI > Personas | enum | no | none stated | public-docs (personas) | Demographics |
| Persona company size, industry, role seniority, job title | AEI > Personas | enum and text | no | none stated | public-docs (personas) | Employment |
| Persona motivations | AEI > Personas | text | no | 500 characters | public-docs (personas) | Carries the most weight |
| Persona pain points | AEI > Personas | text | no | 500 characters | public-docs (personas) | Carries the most weight |
| Prompt topic | Prompt Designer CSV | text | yes | none stated | public-docs (prompt designer) | Concept to rank for in AI answers |
| Prompt text | Prompt Designer CSV | text | yes | none stated | public-docs (prompt designer) | Query sent to answer engines |
| Prompt tags | Prompt Designer CSV | list | no | none stated | public-docs (prompt designer) | |
| Prompt regions | Prompt Designer CSV | list | no | none stated | public-docs (prompt designer) | |
| Skill archive | Context Manager > Skills | `.zip` or `.skill` | no | none stated | public-docs (about) | Reusable workflow instructions |
| Agent instructions | Agents | markdown | yes | none stated | public-docs (building blocks) | Plus inputs, outputs, tools, context, triggers |
| Monitor query | Agent triggers | text | yes | 2,000 characters | public-docs (llms-full) | Operational, not company context |

## Not found

- Required fields and size limits on the six knowledge records. The docs describe them as generated prose, with no field schema.
- Character limits on the Brand Kit text fields.
- Section headings inside each knowledge record.
- The Personas count limit. The docs say a limit exists but not its value.
- Any API or MCP write path for the knowledge records.
