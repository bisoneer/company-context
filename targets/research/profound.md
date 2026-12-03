---
tool: Profound
vendor_url: https://www.tryprofound.com
category: ai-visibility
retrieved: 2026-12-02
status: verified
sources:
  - url: https://app.tryprofound.com/
    type: admin-ui
    retrieved: 2026-12-02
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

Profound tracks how brands appear in AI answer engines. Its Context Manager holds brand context as "Brand Context", a shared memory scoped per category. Most of it is generated: Profound distills uploaded sources, synced data and website analysis into records, and the user reviews and corrects them. User edits outrank every other source.

The `admin-ui` source is a Context Manager export for one category. It gives the real group and section structure, which the public docs only summarize. Brand Kit, Knowledge Base, Personas and Prompt Designer were not in the export, so those rows come from public docs only.

## How context gets in

- Brand Kit: enter a landing-page URL. Profound generates the brand identity and the user edits the text fields.
- Knowledge Base: upload documents, scrape pages, crawl a sitemap, or import from Notion and Google Drive. Auto-sync is off by default. Uploads reach the knowledge records in about 5 minutes.
- Synced data: Slack, email and call-recording sources, each with an opt-in "context ingestion" toggle. Set up with the vendor team.
- Identified gaps: Profound asks one question at a time in chat and applies the answers to the matching record.
- Direct edits: any section can be corrected in place.
- Export: Brand Context exports to markdown, one heading per group and section, with a stable slug path per section and a line count (admin-ui).
- Personal Context: memories per user, separate from brand context.
- Skills: reusable instruction files uploaded as `.zip` or `.skill` archives, shared across the organization.
- Prompt Designer: topics and prompts by CSV, generator or manual entry. This is tracking configuration, not brand context.
- Agents and Workflows can read Brand Kit fields one at a time through a retrieval node.

## Brand Context structure

Six groups, 19 sections. Each section has a slug of the form `group/section`. Each section holds a list of short, self-contained statements, one per line. The export reports lines exported against total lines per section. There are no typed fields inside a section.

| Group | Sections |
|---|---|
| audience | buyer journey, buyer personas, ICP, pain points / jobs / objections |
| company | company overview, general facts, glossary, people and responsibilities, positioning, voice and tone |
| execution | content calendar, in-progress projects |
| market | competitors, differentiation |
| offerings | capabilities, features and services, pricing and packaging, use cases |
| strategy | content policies, narrative pillars, OKRs and priorities |

Translation: Profound stores competitors under `market`, not as its own record, and the public docs' "Competitor record" is the `market` group. Voice rules live in `company/voice-and-tone` and `strategy/content-policies` as ordinary statements (naming, active voice, banned constructions, audience adaptation, style guide, roadmap disclaimers). Glossary, people-to-responsibility mapping, in-progress projects and a content calendar have their own sections, which none of the other tools in this batch have.

## Inputs

| Field | Where | Type | Required | Limit | Source | Notes |
|---|---|---|---|---|---|---|
| Buyer journey | audience/buyer-journey | statement list | no | none stated | admin-ui | |
| Buyer personas | audience/buyer-personas | statement list | no | none stated | admin-ui | Distinct from the AEI Personas below |
| ICP | audience/icp | statement list | no | none stated | admin-ui | |
| Pain points, jobs and objections | audience/pain-points-jobs-objections | statement list | no | none stated | admin-ui | |
| Company overview | company/company-overview | statement list | no | none stated | admin-ui | |
| General facts | company/general-facts | statement list | no | none stated | admin-ui | |
| Glossary | company/glossary | statement list | no | none stated | admin-ui | |
| People and responsibilities | company/people-and-responsibilities | statement list | no | none stated | admin-ui | Roles mapped to areas of ownership |
| Positioning | company/positioning | statement list | no | none stated | admin-ui | |
| Voice and tone | company/voice-and-tone | statement list | no | none stated | admin-ui | |
| Content calendar | execution/content-calendar | statement list | no | none stated | admin-ui | |
| In-progress projects | execution/in-progress-projects | statement list | no | none stated | admin-ui | |
| Competitors | market/competitors | statement list | no | none stated | admin-ui | |
| Differentiation | market/differentiation | statement list | no | none stated | admin-ui | |
| Capabilities | offerings/capabilities | statement list | no | none stated | admin-ui | |
| Features and services | offerings/features-and-services | statement list | no | none stated | admin-ui | |
| Pricing and packaging | offerings/pricing-and-packaging | statement list | no | none stated | admin-ui | |
| Use cases | offerings/use-cases | statement list | no | none stated | admin-ui | |
| Content policies | strategy/content-policies | statement list | no | none stated | admin-ui | |
| Narrative pillars | strategy/narrative-pillars | statement list | no | none stated | admin-ui | |
| OKRs and priorities | strategy/okrs-and-priorities | statement list | no | none stated | admin-ui | |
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

- Required flags and size limits on the 19 sections. Both sources show prose statements with no field schema.
- Character limits on the Brand Kit text fields.
- Personas count limit. The docs say a limit exists but not its value.
- Any API or MCP write path for Brand Context.
- Whether the six public-docs record names (Company, Audience, Competitor, Offerings, Strategy, Execution) are an older layout. The export uses `market` in place of Competitor.
