---
tool: ZoomInfo
vendor_url: https://www.zoominfo.com
category: abm
retrieved: 2026-12-02
status: verified
sources:
  - url: https://app.zoominfo.com/
    type: admin-ui
    retrieved: 2026-12-02
  - url: https://help.zoominfo.com/s/article/How-to-Set-Up-AI-Context-in-the-Admin-Portal
    type: help-center
    retrieved: 2026-12-02
  - url: https://help.zoominfo.com/s/article/How-to-Create-an-ICP
    type: help-center
    retrieved: 2026-12-02
  - url: https://help.zoominfo.com/s/article/How-to-Configure-Account-Fit-Score-in-the-Admin-Portal
    type: help-center
    retrieved: 2026-12-02
  - url: https://help.zoominfo.com/s/article/How-to-Set-Up-Intent-and-Topic-Clusters-as-an-Admin-with-ZoomInfo-Copilot
    type: help-center
    retrieved: 2026-12-02
  - url: https://help.zoominfo.com/s/article/How-to-Set-Up-Target-Accounts-as-an-Admin-with-Copilot
    type: help-center
    retrieved: 2026-12-02
  - url: https://help.zoominfo.com/s/article/How-to-Set-Up-Admin-Defined-Territories-in-ZoomInfo-Copilot
    type: help-center
    retrieved: 2026-12-02
  - url: https://help.zoominfo.com/s/article/How-to-Set-Up-Buying-Groups-on-ZoomInfo-Copilot
    type: help-center
    retrieved: 2026-12-02
  - url: https://help.zoominfo.com/s/article/What-are-Whitespace-Companies-in-ZoomInfo-Copilot
    type: help-center
    retrieved: 2026-12-02
  - url: https://gtm.ai/docs/mcp/tools/gtm-context
    type: public-docs
    retrieved: 2026-12-02
  - url: https://gtm.ai/docs/mcp/tools/update-gtm-context
    type: public-docs
    retrieved: 2026-12-02
---

# ZoomInfo

ZoomInfo keeps company context in its Admin Portal under "AI Context" (requires a GTM Studio license). It uses that context for account insights, AI emails, meeting briefs and prioritization. The same objects are readable and writable through an MCP server and a CLI.

The `admin-ui` source covers field labels, the one required flag and numeric caps seen on the Company Overview, Offerings, Personas, ICP, Competitors, Intelligence and Intent pages. The Offerings, Personas, ICP and Competitors pages were captured as list views, so their per-record field labels and required flags come from help articles only. Target Accounts, Territories and Buying Groups were not opened in the admin UI.

## How context gets in

- Admin Portal forms: one record per offering, persona, competitor and ICP. Multi-value fields take one entry per line.
- Generate with Agent Teams: a button on Company Overview that researches the web and fills the whole form (admin-ui).
- Custom sections: any record can take extra sections (name, description, content). Company Overview has an "Add custom section" control.
- Record metadata: cards show a last-updated date and a source tag, such as AI-generated (admin-ui).
- API/MCP read: `get_gtm_context` returns role, elevator pitch, strategic priorities, offerings, personas, ICP segments and competitors. Compressed mode is about 1,000 tokens. Detailed mode is about 3,000-5,000.
- API/MCP write: `update_gtm_context` takes a `query` and optional `sourceMaterial` (about 2,000 words per call). It files the content against the right records. Admin only. Uses credits.
- CLI: reads context. Observed in use to have no persona delete, so deletes go through the UI.
- File upload (CSV): Target Accounts, territories (bulk), ICP win/loss data, Account Fit Score customer list.
- CRM sync: Target Accounts and Account Fit Score pull from a connected CRM. Salesforce and HubSpot appear as Account Fit Score data sources (admin-ui).
- Marketing collateral upload: AI-recommended Intent topics from product briefs, decks or a spoken description.

## Inputs

| Field | Where | Type | Required | Limit | Source | Notes |
|---|---|---|---|---|---|---|
| Company description | Company Overview | text | yes | none stated | admin-ui, help-center (AI Context) | Mission and core values. The only field marked required on this page |
| Elevator pitch | Company Overview | text | no | none stated | admin-ui, help-center (AI Context) | Concise pitch sellers use in outreach |
| Strategic priorities | Company Overview | text | no | none stated | admin-ui, help-center (AI Context) | Expansion targets, verticals, competitive displacement |
| Company website | Company Overview | url | no | none stated | admin-ui | Primary site URL |
| Key GTM challenges | Company Overview | text | no | none stated | admin-ui | Go-to-market problems the company is solving |
| Custom section (name, description, content) | Company Overview, offerings, personas, competitors | text | no | none stated | admin-ui, help-center (AI Context) | Excluded from the MCP read in both modes |
| Alert settings (digests, breaking alerts, pre/post-meeting briefs) | Company Overview > Alerts | toggles | no | none stated | help-center (AI Context) | Operational, not company context |
| Offering name | Products & Services | text | unverified | none stated | help-center (AI Context) | One record per offering. List page has search, filters, sort and a grid/list toggle (admin-ui) |
| Offering description | Products & Services | text | unverified | none stated | help-center (AI Context) | What it does and who it serves |
| Offering web page | Products & Services | url | unverified | none stated | help-center (AI Context) | |
| Value propositions | Products & Services | list | unverified | none stated | help-center (AI Context) | One per line |
| Pain points solved | Products & Services | list | unverified | none stated | help-center (AI Context) | One per line |
| Proof points | Products & Services | list | unverified | none stated | help-center (AI Context) | Outcomes, results, examples |
| Typical competitors for this offering | Products & Services | list | unverified | none stated | help-center (AI Context) | One per line |
| Typical buyer ICPs | Products & Services | list | unverified | none stated | help-center (AI Context) | One per line |
| Personas involved in evaluation | Products & Services | list | unverified | none stated | help-center (AI Context) | One per line |
| Record source and last updated | Record cards | read-only metadata | n/a | n/a | admin-ui | Date plus a source tag. Not user-entered |
| Persona name | Personas | text | unverified | none stated | help-center (AI Context) | Buyer role or stakeholder group |
| Persona description | Personas | text | no | none stated | help-center (AI Context) | |
| Titles or roles | Personas | list | no | none stated | help-center (AI Context) | One per line |
| What they care about | Personas | text | no | none stated | help-center (AI Context) | |
| Pain points | Personas | list | no | none stated | help-center (AI Context) | One per line |
| Objectives and motivations | Personas | list | no | none stated | help-center (AI Context) | One per line |
| Relevant offerings | Personas | list | no | none stated | help-center (AI Context) | One per line |
| ICP name | Settings > Ideal Customer Profile | text | yes | none stated | help-center (Create an ICP) | Multiple ICPs allowed |
| ICP attributes with weights | Settings > Ideal Customer Profile | attribute picker + slider | yes | none stated | help-center (Create an ICP) | Examples: company size, location, industry, technologies |
| ICP win/loss data (AI ICP) | Settings > Ideal Customer Profile | CSV | no | 500 to 20,000 records | help-center (Create an ICP) | Fields mapped to ZoomInfo fields on upload. Result in about 24 hours |
| ICP linked offerings and personas | AI Context ICP section | links | no | none stated | help-center (Admin Portal overview, search snippet) | Detail not captured. unverified |
| Competitor name | Competitors | text | unverified | none stated | help-center (AI Context) | List page has an add action, search, filters, sort and an AI chat shortcut (admin-ui) |
| Competitor description | Competitors | text | unverified | none stated | help-center (AI Context) | How the market sees them |
| Competitor URL | Competitors | url | unverified | none stated | help-center (AI Context) | |
| Competitor products | Competitors | list | unverified | none stated | help-center (AI Context) | One per line |
| Reasons they win | Competitors | list | unverified | none stated | help-center (AI Context) | One per line |
| Reasons they lose | Competitors | list | unverified | none stated | help-center (AI Context) | One per line |
| Customers we won | Competitors | list | unverified | none stated | help-center (AI Context) | Customers, examples or scenarios |
| Our competing products | Competitors | list | unverified | none stated | help-center (AI Context) | One per line |
| Account Fit Score data source | Intelligence > Account Fit Score | enum | unverified | CRM sources seen: Salesforce, HubSpot | admin-ui | Table columns: name, status, data source, modified, actions. Also a customer-list CSV path |
| Account Fit Score CRM object and conditions | Intelligence | filter rows | no | up to 10 conditions | help-center (AFS) | Field, operator, value. Refreshes every 90 days |
| Account Fit Score customer list | Intelligence | CSV of website URLs | no | at least 50 (100+ advised) | help-center (AFS) | |
| Account Fit Score bands | Intelligence > Account Fit Score | read-only enum | n/a | Low 21-50, Moderate 51-85, Great 86-100 | admin-ui | Model output, not an input |
| Intent topics assigned | Intent > Sales Topics | topic picker | no | 500 topics (counter shown as used/500) | admin-ui | Columns: topic, category, offering, date assigned, company count. Scope (per user or org) unverified |
| Topic offering link | Intent > Sales Topics | reference | no | none stated | admin-ui | Topics map to an offering |
| Recommended Intent topics | Intent > Recommendations | generated list | no | none stated | admin-ui | Columns include propensity, trend, AI source and assignment. Quick filters: high propensity, trending up, unassigned, new, favorites, offering topics |
| Topic cluster (name, Sales or Marketing, topics) | Intent > Topic Clusters | named group | no | 50 clusters | admin-ui, help-center (Intent) | Card shows topic count, an "Active in" platform tag and a Default tag. Scores take up to 24 hours |
| AI-recommended Intent inputs | Intent | offerings, collateral files, spoken description | no | none stated | help-center (Intent) | |
| Target Accounts | Configurations > Targeting | CRM sync or CSV | no | none stated | help-center (Target Accounts) | CSV fields mapped on upload. Sample template provided |
| Territory (name, filters, assigned users) | Targeting > Territories | rule set | no | none stated | help-center (Territories) | Filters on industry, city, revenue, employee count. Round-robin for shared territories |
| Whitespace feed type | Configurations > Targeting > Whitespace | enum | no | Shared, User-Defined, Admin-Defined | help-center (Whitespace) | Admin-Defined supports round-robin routing for overlapping territories. Good-fit scoring falls back to an LLM when no Account Fit Score exists |
| Public Buying Group | Targeting > Buying Groups | persona rows | no | see Notes | help-center (Buying Groups) | Per persona: job titles, departments, job functions, management levels |
| Private Buying Group | Lists and records > Buying Groups | persona rows | no | up to 8 personas per group, 20 groups per user, 18 templates | help-center (Buying Groups) | User-level, not admin context |
| Domains | Domains | url list | no | none stated | help-center (AI Context) | Web properties for the tracking script. Not company context |
| Routing | Routing | rules | no | none stated | help-center (AI Context) | Coverage model, not company context |

## Not found

- Per-record field labels and required flags for Offerings, Personas, ICP and Competitors in the admin UI. Only list pages were captured, so those rows stay `unverified`.
- Character limits on any text box.
- Admin-UI field lists for Target Accounts, Territories and Buying Groups.
- Field list for Public Buying Group creation (article text was cut off in capture).
- Whether the Account Fit Score name and data source are required.
- Whether the 500-topic cap is per user or per organization.
- Account AI tab contents (the tab was empty in the capture).
