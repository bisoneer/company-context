---
tool: schema.org Organization markup
vendor_url: https://schema.org
category: seo
retrieved: 2026-12-02
status: verified
sources:
  - url: https://developers.google.com/search/docs/appearance/structured-data/organization
    type: public-docs
    retrieved: 2026-12-02
  - url: https://schema.org/Organization
    type: public-docs
    retrieved: 2026-12-02
  - url: https://schema.org/Thing
    type: public-docs
    retrieved: 2026-12-02
---

# schema.org Organization markup

Not a product. A public vocabulary that search engines and AI answer engines read from a JSON-LD block on a company's home page. It is the entity-level description of the company: name, legal name, founding date, address, contact, identifiers and the other pages that are about the same company (sameAs). Google documents the subset it uses.

Google states there are no required properties and recommends adding as many relevant ones as possible. Some properties only disambiguate the organization from similarly named ones. Others, such as logo, can change what appears in search results.

## How context gets in

- JSON-LD block: a script tag of type application/ld+json on the home page, with an Organization object. The company's web team pastes it. Nothing is submitted to Google.
- Validation: Google's Rich Results Test and Search Console report parse errors. Not part of this repo.

## Inputs

| Field | Where | Type | Required | Limit | Source | Notes |
|---|---|---|---|---|---|---|
| name | Organization | text | no | none stated | public-docs | Google: use the same name as the site name |
| alternateName | Organization | text | no | none stated | public-docs | Defined on Thing. Google: match the site's alternate name |
| legalName | Organization | text | no | none stated | public-docs | Registered name, when different from name |
| url | Organization | url | no | none stated | public-docs | Defined on Thing. The company website |
| description | Organization | text | no | none stated | public-docs | |
| foundingDate | Organization | date | no | ISO 8601 | public-docs | A year alone is valid ISO 8601 |
| sameAs | Organization | list of url | no | none stated | public-docs | Defined on Thing. Profiles and listings on other sites |
| logo | Organization | url | no | none stated | public-docs | Can influence the logo shown in results |
| address | Organization | postal address | no | none stated | public-docs | Street, locality, region, postal code, country (ISO 3166-1 alpha-2) |
| email | Organization | text | no | none stated | public-docs | |
| telephone | Organization | text | no | none stated | public-docs | Country and area code |
| contactPoint | Organization | contact point | no | none stated | public-docs | Email and telephone |
| duns | Organization | text | no | none stated | public-docs | Google prefers iso6523Code with prefix 0060 |
| leiCode | Organization | text | no | none stated | public-docs | Google prefers iso6523Code with prefix 0199 |
| iso6523Code | Organization | text | no | none stated | public-docs | |
| naics | Organization | text | no | none stated | public-docs | |
| taxID | Organization | text | no | none stated | public-docs | Must match the address country |
| vatID | Organization | text | no | none stated | public-docs | |
| globalLocationNumber | Organization | text | no | none stated | public-docs | GS1 location number |
| numberOfEmployees | Organization | quantitative value | no | none stated | public-docs | A number or a min and max |

## Not found

- Any required property. Google says there are none.
- A limit on the number of sameAs entries.
- Merchant properties (return policy, shipping policy, member program) are out of scope for B2B software and not mapped.
