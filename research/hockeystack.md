---
tool: HockeyStack
vendor_url: https://www.hockeystack.com
category: abm
retrieved: 2026-12-02
status: partial
sources:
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

HockeyStack keeps company context on its "Atlas" page. A free-text Business Context card, plus separate Personas, Account Segments and Products cards, feeds its AI account insights and its Sales Agents (prospecting task generation). Sales Agents are limited-access.

## How context gets in

- Atlas > Business Context: a free-text description (current version tab) plus a Documents tab for uploads (one-pagers, case studies, battle cards, ICP definition).
- Atlas > Personas: one record per buyer role, plus a Stakeholder Mapping tab that auto-maps contacts at target accounts to personas.
- Atlas > Account Segments: ICP criteria. Required by every prospecting motion.
- Atlas > Products: one record per offering. Required by every prospecting motion.
- Atlas > Email Examples: sample outreach emails that teach tone and structure.
- Atlas > AI Properties: custom research questions answered per account.
- Per-deal context: auto-generated from CRM, call recordings and email, plus pasted text or PNG/JPEG uploads. Operational, not company context.
- CRM, call-recording and email integrations feed all of the above.

## Inputs

| Field | Where | Type | Required | Limit | Source | Notes |
|---|---|---|---|---|---|---|
| Company description | Business Context > Current Version | free text | no | none stated | public-docs (config guide) | Docs suggest: what you do and sell, target customers, differentiators, reasons buyers purchase, preferred terminology |
| Supporting documents | Business Context > Documents | file upload | no | none stated | public-docs (config guide) | One-pagers, case studies, competitive battle cards, ICP definition |
| Persona name | Personas | text | yes | unique within workspace | public-docs (personas) | |
| Persona department | Personas | enum | yes | "Other" excluded | public-docs (personas) | |
| Persona subdepartments | Personas | enum list | no | depends on department | public-docs (personas) | |
| Persona job levels | Personas | enum list | yes | at least one | public-docs (personas) | Examples: C-Level, Director, Manager |
| Persona title keywords (include) | Personas | comma list | no | none stated | public-docs (personas) | Title must match at least one |
| Persona title keywords (exclude) | Personas | comma list | no | none stated | public-docs (personas) | Disqualifies a title match |
| Persona description | Personas | text | yes | 1,000 characters | public-docs (personas) | Who they are, what they care about, why they matter |
| Account segment (ICP criteria) | Account Segments | filter set | yes for motions | unverified | public-docs (config guide) | Field-level detail not found |
| Product name | Products | text | yes | none stated | public-docs (products) | |
| Product description | Products | text | no | none stated | public-docs (products) | What it does, who it is for, differentiators |
| Email example instructions | Email Examples | text | unverified | none stated | public-docs (config guide) | Scenario, such as cold outbound to a persona |
| Email example subject | Email Examples | text | unverified | none stated | public-docs (config guide) | |
| Email example body | Email Examples | text | unverified | none stated | public-docs (config guide) | |
| AI property name | AI Properties | text | yes | none stated | public-docs (account intelligence guide) | |
| AI property instructions | AI Properties | text | yes | none stated | public-docs (account intelligence guide) | What to look for |
| AI property output type | AI Properties | enum | yes | Yes/No plus other types | public-docs (account intelligence guide) | Full list not captured |
| Motion outreach strategy prompt | Prospecting Task Generation | text | yes | none stated | public-docs (config guide) | Tone, angle, context for a play |
| Motion personas, views, product, task types, rank | Prospecting Task Generation | references | yes | at least one persona and segment | public-docs (config guide) | Task types: Email, LinkedIn Message, Call, Research |
| Role daily task cap | Workspace Settings > Team | number | no | default 10 | public-docs (config guide) | Operational, not company context |

## Not found

- Any size limit on the Business Context description or documents.
- Allowed document formats for Business Context uploads.
- Field list for Account Segments.
- Output type list for AI Properties beyond Yes/No.
- Whether competitors have their own record type. Public docs treat competitive positioning as an uploaded document.
- Required flags for Email Examples fields.
