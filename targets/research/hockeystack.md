---
tool: HockeyStack
vendor_url: https://www.hockeystack.com
category: abm
retrieved: 2026-12-02
status: verified
sources:
  - url: https://app.hockeystack.com/
    type: admin-ui
    retrieved: 2026-12-02
  - url: https://agents-docs.hockeystack.com/sales-agents/configuration
    type: public-docs
    retrieved: 2026-12-02
  - url: https://agents-docs.hockeystack.com/sales-agents/configuration/personas
    type: public-docs
    retrieved: 2026-12-02
  - url: https://docs.hockeystack.com/revenue-agents/configuration
    type: public-docs
    retrieved: 2026-12-02
  - url: https://docs.hockeystack.com/account-intelligence/account-intelligence-configuration-guide
    type: public-docs
    retrieved: 2026-12-02
  - url: https://docs.hockeystack.com/marketing-intelligence/the-hockeystack-data-model/navigating-the-atlas-page
    type: public-docs
    retrieved: 2026-12-02
  - url: https://docs.hockeystack.com/revenue-agents/deal-context
    type: public-docs
    retrieved: 2026-12-02
---

# HockeyStack

HockeyStack keeps company context on its "Atlas" page. One free-text Business Context card, plus separate Personas, Account Segments and Products cards, feeds its AI account insights and its Sales Agents (prospecting task generation). Sales Agents are limited-access.

The `admin-ui` source is two screens: the Business Context modal and the Personas modal. A pasted export of the Business Context text shows how it gets used in practice. Account Segments, Products, Email Examples and AI Properties were not opened in the admin UI, so those rows come from public docs only.

## How context gets in

- Atlas > Business Context: one free-text box with a hard cap. Tabs are Current Version and History, so edits are versioned. Save stays disabled until the text changes. The box is fed into AI prompts as-is (admin-ui).
- Business Context documents: public docs describe an upload tab (one-pagers, case studies, battle cards, ICP definition). The admin capture showed no such tab. unverified.
- Atlas > Personas: one record per buyer role. List has search, an Add Persona button, and row actions for edit, duplicate, delete and expand. A Stakeholder Mapping tab auto-maps contacts at target accounts to personas (admin-ui).
- Atlas > Account Segments: ICP criteria. Required by every prospecting motion.
- Atlas > Products: one record per offering. Required by every prospecting motion.
- Atlas > Email Examples: sample outreach emails that teach tone and structure.
- Atlas > AI Properties: custom research questions answered per account.
- Per-deal context: auto-generated from CRM, call recordings and email, plus pasted text or PNG/JPEG uploads. Operational, not company context.
- CRM, call-recording and email integrations feed all of the above.

## How the single text box gets structured in practice

The cap forces everything into one document, so users add their own headings. A pasted export shows this pattern (structure only):

1. Company overview.
2. Common buying triggers.
3. Capabilities, grouped by product area.
4. Customer outcomes.
5. Competitive advantages.
6. ICP characteristics: size by revenue, headcount, industries, geography, pain points. Fit is tiered (core, expansion, upper segment).
7. Competitor battlecards, one block per competitor: overview, our differentiators, landmines to raise, objection handling ("what they say about us"), feature-comparison table.
8. Email sequences: a play name, then numbered emails. Each has a day offset, a send mode, a subject line and a body. Bodies use `{{first_name}}`-style merge tokens and inline snippet-insert placeholders.

Translation: competitors, ICP tiers, battlecards and email sequences are all real structures here, stored as prose. They compete for one 25,000-character budget, so a schema that renders to this tool needs a size budget.

## Inputs

| Field | Where | Type | Required | Limit | Source | Notes |
|---|---|---|---|---|---|---|
| Business context text | Business Context > Current Version | free text | no | 25,000 characters | admin-ui | Prompt text asks for products, target customers, personas, case studies and competitive landscape |
| Business context history | Business Context > History | read-only versions | n/a | n/a | admin-ui | |
| Supporting documents | Business Context > Documents | file upload | no | none stated | public-docs (config guide) | Tab not seen in admin capture. unverified |
| Persona name | Personas | text | yes | unique within workspace | public-docs (personas) | |
| Persona category tag | Personas | enum | unverified | none stated | admin-ui | Shown as a tag column in the list |
| Persona department | Personas | enum | yes | "Other" excluded | public-docs (personas) | |
| Persona subdepartments | Personas | enum list | no | depends on department | public-docs (personas) | |
| Persona job levels | Personas | enum list | yes | at least one | public-docs (personas) | Examples: C-Level, Director, Manager |
| Persona title keywords (include) | Personas | comma list | no | none stated | public-docs (personas) | Title must match at least one |
| Persona title keywords (exclude) | Personas | comma list | no | none stated | public-docs (personas) | Disqualifies a title match |
| Persona description | Personas | text | yes | 1,000 characters | public-docs (personas) | Who they are, what they care about, why they matter |
| Persona last updated | Personas | read-only date | n/a | n/a | admin-ui | List column |
| Account segment (ICP criteria) | Account Segments | filter set | yes for motions | unverified | public-docs (config guide) | Field-level detail not found |
| Product name | Products | text | yes | none stated | public-docs (products) | |
| Product description | Products | text | no | none stated | public-docs (products) | What it does, who it is for, differentiators |
| Email example instructions | Email Examples | text | unverified | none stated | public-docs (config guide) | Scenario, such as cold outbound to a persona |
| Email example subject | Email Examples | text | unverified | none stated | public-docs (config guide) | |
| Email example body | Email Examples | text | unverified | none stated | public-docs (config guide) | Merge-token syntax seen in the pasted export |
| AI property name | AI Properties | text | yes | none stated | public-docs (account intelligence guide) | |
| AI property instructions | AI Properties | text | yes | none stated | public-docs (account intelligence guide) | What to look for |
| AI property output type | AI Properties | enum | yes | Yes/No plus other types | public-docs (account intelligence guide) | Full list not captured |
| Motion outreach strategy prompt | Prospecting Task Generation | text | yes | none stated | public-docs (config guide) | Tone, angle, context for a play |
| Motion personas, views, product, task types, rank | Prospecting Task Generation | references | yes | at least one persona and segment | public-docs (config guide) | Task types: Email, LinkedIn Message, Call, Research |
| Role daily task cap | Workspace Settings > Team | number | no | default 10 | public-docs (config guide) | Operational, not company context |

## Not found

- Allowed document formats for Business Context uploads, and whether the upload tab exists in the current UI.
- Field list for Account Segments.
- Output type list for AI Properties beyond Yes/No.
- Required flags for Email Examples fields.
- Whether competitors ever get their own record type. Both sources hold them as prose (a document in public docs, battlecard text in the export).
- Persona category tag options and whether the tag is required.
