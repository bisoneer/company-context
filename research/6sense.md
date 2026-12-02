---
tool: 6sense
vendor_url: https://6sense.com
category: abm
retrieved: 2026-12-02
status: partial
sources:
  - url: https://support.6sense.com/docs/set-up-context-library-for-ai-inputs
    type: help-center
    retrieved: 2026-12-02
  - url: https://support.6sense.com/docs/ai-settings
    type: help-center
    retrieved: 2026-12-02
---

# 6sense

6sense keeps AI context in a Context Library under Settings > AI Settings. It is organized per product. Each product has company and product details plus marketing and sales material. 6sense generates a summary from those inputs, and an admin reviews and edits it before confirming. AI email and the RevvyAI assistant read it. The library only works when AI Settings is on for the organization.

Admin-UI screens and exports were not provided for 6sense. This note is public docs only.

## How context gets in

- Form, one product at a time: pick a product from a dropdown, then fill Company/Product Details and Marketing/Sales Material.
- Case studies and sales documents: attached per product. Not selectable per account or industry. Every case study on a product is available to the AI.
- Generated summary: built from the inputs, edited and confirmed by an admin. Editable any time afterward.
- Access control: a master AI and MCP toggle, plus per-capability toggles. Custom roles can remove RevvyAI or MCP access for specific users. Only primary and application admins manage the page.
- MCP: 6sense exposes an MCP server. Its context tools were not checked.

Translation: 6sense models the offering as the top-level container. Competitors, personas, case studies and differentiators hang off each product, and the docs say mixing products in one entry degrades output.

## Inputs

| Field | Where | Type | Required | Limit | Source | Notes |
|---|---|---|---|---|---|---|
| Product | Context Library | dropdown | yes | one per configuration pass | help-center | Everything below applies to the selected product |
| Product display name | Company/Product Details | text | unverified | none stated | help-center | |
| Website URL | Company/Product Details | url | unverified | none stated | help-center | |
| Company and product description | Company/Product Details | text | unverified | "brief" | help-center | No character limit stated |
| Competitors | Company/Product Details | list of name and URL | unverified | none stated | help-center | |
| Competitor differentiators | Company/Product Details | text | no | none stated | help-center | Listed as "if applicable" |
| GTM partners or integrations | Company/Product Details | list | unverified | none stated | help-center | |
| Target personas | Marketing/Sales Material | list | unverified | 20 | help-center | |
| Persona pain points | Marketing/Sales Material | text per persona | unverified | none stated | help-center | |
| Persona value propositions | Marketing/Sales Material | text per persona | unverified | none stated | help-center | |
| Case studies and sales documents | Marketing/Sales Material | files | unverified | none stated | help-center | Product-level only |
| Generated summary | Context Library | text | yes to confirm | none stated | help-center | Editable before confirming |
| AI Settings master switch | AI Settings > AI and MCP | toggle | yes to use | off by default | help-center | Gate for the Context Library |

## Not found

- Required flags on any field. The article lists inputs but not which are mandatory.
- Character limits and accepted file types and sizes for documents.
- Whether the product list comes from 6sense configuration or can be created in the library.
- A write API or MCP tool for the Context Library.
- Admin-UI screens for this feature.
