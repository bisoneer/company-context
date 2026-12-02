---
tool: Dreamdata
vendor_url: https://dreamdata.io
category: attribution
retrieved: 2026-12-02
status: partial
sources:
  - url: https://docs.dreamdata.io/article/23sqgs35gu-mcp-server
    type: help-center
    retrieved: 2026-12-02
  - url: https://developer.dreamdata.io/mcp/mcp-server
    type: public-docs
    retrieved: 2026-12-02
  - url: https://docs.dreamdata.io/article/36xcjzyl69-analytics-hub-agent
    type: help-center
    retrieved: 2026-12-02
  - url: https://dreamdata.io/dreamdata-ai
    type: public-docs
    retrieved: 2026-12-02
---

# Dreamdata

Dreamdata has no user-authored company-context store. Its AI features (an Analytics Agent in Analytics Hub, an MCP server, and a data-warehouse export) answer from the account's own touchpoint and revenue data through a semantic layer. Context here means data, not narrative. The docs found describe no description, ICP, persona, competitor or voice inputs.

Admin-UI screens and exports were not provided for Dreamdata. This note is public docs only.

## How context gets in

- Integrations: CRM, ad platforms and web tracking feed the account-based data model. Not company context.
- Audiences: defined in plain language through the MCP server or the Audience Hub, using firmographics, behavior events and pipeline stages with time windows. Saved audiences can be reopened and synced out.
- Saved reports: Analytics Hub reports and dashboards are the reusable unit. The MCP server runs them, builds new ones and saves them back.
- MCP server: hosted, sign-in with the existing account, available on all plans. Saving audiences needs an optional permission and an explicit confirmation each time. Saving only creates, it never overwrites.
- Analytics Agent: enabled account-wide by an admin. Answers expose the metrics, date range, filters and attribution model chosen, and can be corrected in a configurator.
- Data Warehouse: the account-based model can be exported to the customer's own warehouse for custom agents. Needs the add-on.

Translation: for this tool the closest thing to context is a saved audience definition, which is a filter set. A schema that wants to feed it exports ICP and persona criteria as filters, not as prose.

## Inputs

| Field | Where | Type | Required | Limit | Source | Notes |
|---|---|---|---|---|---|---|
| Audience definition | Audience Hub, MCP | filter set | no | none stated | public-docs | Firmographic, behavior and pipeline-stage filters with time windows |
| Audience name, type, folder | Audience Hub, MCP save | text and enum | yes on save | none stated | public-docs | Shown for confirmation before saving |
| Saved report | Analytics Hub | report config | no | none stated | help-center | Metrics, date range, filters, attribution model |
| Account currency | Account settings | enum | no | none stated | public-docs | Agents read it before writing money amounts |
| Analytics Agent switch | Account settings | toggle | no | account-wide | help-center | Admin enables it. On by default for newer accounts |
| MCP save-audience permission | MCP authorization | consent | no | optional | public-docs | Without it the MCP server is read-only for audiences |

## Not found

- Any free-text company, product, persona, competitor or voice field.
- A custom-instructions or prompt-context setting for the Analytics Agent.
- Filter property names and limits. They are discovered per account at run time.
- Admin-UI screens for these settings.
- The vendor's own published ICP page, which describes who Dreamdata sells to and is not a context input.
