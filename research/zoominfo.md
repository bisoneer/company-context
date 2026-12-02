---
tool: ZoomInfo
vendor_url: https://www.zoominfo.com
category: abm
retrieved: 2026-12-02
status: verified
sources:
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
  - url: https://gtm.ai/docs/mcp/tools/gtm-context
    type: public-docs
    retrieved: 2026-12-02
  - url: https://gtm.ai/docs/mcp/tools/update-gtm-context
    type: public-docs
    retrieved: 2026-12-02
---

# ZoomInfo

ZoomInfo keeps company context in its Admin Portal under "AI Context" (requires a GTM Studio license). It uses that context for account insights, AI emails, meeting briefs and prioritization. The same objects are readable and writable through an MCP server and CLI.

## How context gets in

- Admin Portal forms: one record per offering, persona, competitor and ICP. Multi-value fields take one entry per line.
- Custom sections: any record can take extra sections (name, description, content).
- API/MCP read: `get_gtm_context` returns role, elevator pitch, strategic priorities, offerings, personas, ICP segments and competitors. Compressed mode is about 1,000 tokens. Detailed mode is about 3,000-5,000.
- API/MCP write: `update_gtm_context` takes a `query` and optional `sourceMaterial` (about 2,000 words per call). It files the content against the right records. Admin only. Uses credits.
- File upload (CSV): Target Accounts, territories (bulk), ICP win/loss data, Account Fit Score customer list.
- CRM sync: Target Accounts and Account Fit Score pull from a connected CRM.
- Marketing collateral upload: AI-recommended Intent topics from product briefs, decks or a spoken description.

## Inputs

| Field | Where | Type | Required | Limit | Source | Notes |
|---|---|---|---|---|---|---|
| Company description | Company Overview | text | unverified | none stated | help-center (AI Context) | Company name plus what it does |
| Elevator pitch | Company Overview | text | unverified | none stated | help-center (AI Context) | How teams describe value to prospects |
| Strategic priorities | Company Overview | text | unverified | none stated | help-center (AI Context) | Segments, products, regions in focus |
| Alert settings (digests, breaking alerts, pre/post-meeting briefs) | Company Overview > Alerts | toggles | no | none stated | help-center (AI Context) | Operational, not company context |
| Offering name | Products & Services | text | unverified | none stated | help-center (AI Context) | One record per offering |
| Offering description | Products & Services | text | unverified | none stated | help-center (AI Context) | What it does and who it serves |
| Offering web page | Products & Services | url | unverified | none stated | help-center (AI Context) | |
| Value propositions | Products & Services | list | unverified | none stated | help-center (AI Context) | One per line |
| Pain points solved | Products & Services | list | unverified | none stated | help-center (AI Context) | One per line |
| Proof points | Products & Services | list | unverified | none stated | help-center (AI Context) | Outcomes, results, examples |
| Typical competitors for this offering | Products & Services | list | unverified | none stated | help-center (AI Context) | One per line |
| Typical buyer ICPs | Products & Services | list | unverified | none stated | help-center (AI Context) | One per line |
| Personas involved in evaluation | Products & Services | list | unverified | none stated | help-center (AI Context) | One per line |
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
| ICP linked offerings and personas | AI Context ICP section | links | no | none stated | help-center (Admin Portal overview, search snippet) | Detail not captured. Mark unverified |
| Competitor name | Competitors | text | unverified | none stated | help-center (AI Context) | |
| Competitor description | Competitors | text | unverified | none stated | help-center (AI Context) | How the market sees them |
| Competitor URL | Competitors | url | unverified | none stated | help-center (AI Context) | |
| Competitor products | Competitors | list | unverified | none stated | help-center (AI Context) | One per line |
| Reasons they win | Competitors | list | unverified | none stated | help-center (AI Context) | One per line |
| Reasons they lose | Competitors | list | unverified | none stated | help-center (AI Context) | One per line |
| Customers we won | Competitors | list | unverified | none stated | help-center (AI Context) | Customers, examples or scenarios |
| Our competing products | Competitors | list | unverified | none stated | help-center (AI Context) | One per line |
| Custom section (name, description, content) | Offerings, personas, competitors | text | no | none stated | help-center (AI Context) | Excluded from the MCP read in both modes |
| Account Fit Score CRM object and conditions | Intelligence | filter rows | no | up to 10 conditions | help-center (AFS) | Field, operator, value. Refreshes every 90 days |
| Account Fit Score customer list | Intelligence | CSV of website URLs | no | at least 50 (100+ advised) | help-center (AFS) | |
| Intent topics | Intent | topic picker | no | change quota shown in UI | help-center (Intent) | Applies org-wide |
| Topic cluster (name, Sales or Marketing, topics) | Intent > Topic Clusters | named group | no | cluster count depends on plan | help-center (Intent) | Scores take up to 24 hours |
| AI-recommended Intent inputs | Intent | offerings, collateral files, spoken description | no | none stated | help-center (Intent) | |
| Target Accounts | Configurations > Targeting | CRM sync or CSV | no | none stated | help-center (Target Accounts) | CSV fields mapped on upload. Sample template provided |
| Territory (name, filters, assigned users) | Targeting > Territories | rule set | no | none stated | help-center (Territories) | Filters on industry, city, revenue, employee count |
| Public Buying Group | Targeting > Buying Groups | persona rows | no | see Notes | help-center (Buying Groups) | Per persona: job titles, departments, job functions, management levels |
| Private Buying Group | Lists and records > Buying Groups | persona rows | no | up to 8 personas per group, 20 groups per user, 18 templates | help-center (Buying Groups) | User-level, not admin context |
| Domains | Domains | url list | no | none stated | help-center (AI Context) | Web properties for the tracking script. Not company context |
| Routing and Whitespace | Routing | rules | no | none stated | help-center (AI Context) | Coverage model, not company context |

## Not found

- Which Company Overview and offering fields are required. The public articles mark only some persona fields as optional.
- Character limits on any text box.
- Field list for Public Buying Group creation (article text was cut off in capture).
- The Intelligence, Account Summary and Whitespace articles beyond the Account Fit Score setup.
- Whether the Admin Portal "Key GTM challenges" field exists in public docs (not mentioned in the AI Context article).
