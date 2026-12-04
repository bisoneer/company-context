# company

Tier: core. Records live in `context-tier-1/company/`, one note per record.

What the company is. One record per company or business unit.

Required to save a valid record: `description`, `id`, `name`, `status`, `type`.

## Core fields

### `type`

Required.

**Capture:** Entity type marker.

**Ask:** Do not ask. The agent sets this.

```yaml
type: company
```

### `description`

Required.

**Capture:** What the company does, who it serves and what makes it distinct, in a short paragraph.

**Ask:** A short paragraph. Prefer the company's own words.

**Check first:** `company.boilerplate.long`. If the vault already holds an answer, offer it instead of asking. `python -m tools.prefill` lists them.

```yaml
description: Sample text
```

### `elevator_pitch`

**Capture:** The company in two or three spoken sentences.

**Ask:** A short paragraph. Prefer the company's own words.

```yaml
elevator_pitch: Sample text
```

### `website`

**Capture:** Primary company website.

**Ask:** A short phrase.

```yaml
website: https://example.com/sample
```

### `category`

**Capture:** The market category the company names itself in, such as "security analytics platform".

**Ask:** A short phrase.

```yaml
category: Sample text
```

### `logo`

**Capture:** A public URL to the primary logo image, one that loads without a login. Matches schema.org logo. The usage rules and other variants belong on the visual identity record.

**Ask:** What is the public URL of the company logo? Use the main version on a plain background, the one the website serves. Check that the link opens the image without a login. Do not paste a file path.

```yaml
logo: https://example.com/sample
```

### `legal_name`

**Capture:** The registered legal name, when it differs from the record name. Matches schema.org legalName.

**Ask:** What is the full legal name of the company, as registered, including the suffix such as Inc. or LLC? Leave it out if it is the same as the name.

```yaml
legal_name: Sample text
```

### `founded`

**Capture:** When the company was founded, as a year (2019), a month (2019-06) or a full date (2019-06-14). Matches schema.org foundingDate.

**Ask:** When was the company founded? A year is enough (2019). Add the month or day only if you know it.

```yaml
founded: '2026-01-01'
```

### `profiles`

**Capture:** Every public page that is about the company itself: social accounts, YouTube channels, review and directory listings, Wikipedia and Wikidata entries, extra websites. Matches schema.org sameAs. Pages about a single product belong on the offering. The primary site is the website field, not an entry here.

**Ask:** Where does the company have a public page of its own? Go platform by platform: LinkedIn, X, YouTube (every channel, each as its own entry with a name), Facebook, Instagram, TikTok, GitHub, any podcast or newsletter, the Wikipedia and Wikidata entries if there are any, Crunchbase, the review sites (G2, Capterra, TrustRadius, Trustpilot), Google Business Profile, and app store listings. Take the exact URL of each. Do not invent a URL from a handle. If there is no Wikipedia entry, leave it out. Do not create one.

```yaml
profiles:
- platform: linkedin
  url: https://example.com/sample
  name: Sample text
  handle: Sample text
  notes: Sample text
```

### `id`

Required.

**Capture:** Stable slug. Must equal the file name without .md. Other records point at it.

**Ask:** A short phrase.

```yaml
id: sample-id
```

### `name`

Required.

**Capture:** Human-readable name of this record.

**Ask:** A short phrase.

```yaml
name: Sample text
```

### `status`

Required.

**Capture:** Lifecycle state. Agents write draft. A person moves it to in-review, approved or live. Deprecated records stay for reference.

**Ask:** Pick one: draft, in-review, approved, live, deprecated.

```yaml
status: draft
```

## Extended fields

Ask these only when the person has time or the tool needs them.

### `alternate_names`

**Capture:** Other names the company goes by, such as an abbreviation, a former name, a common misspelling or a brand name. Matches schema.org alternateName.

**Ask:** What else do people call the company? Abbreviations, former names, the name with and without "Inc." or a suffix, and the misspellings you see. Search tools and AI answer engines use these to recognise the company as one entity.

```yaml
alternate_names:
- Sample text
```

### `mission`

**Capture:** Why the company exists.

**Ask:** A short paragraph. Prefer the company's own words.

```yaml
mission: Sample text
```

### `tagline`

**Capture:** The short public line used under the logo.

**Ask:** A short phrase.

```yaml
tagline: Sample text
```

### `boilerplate`

**Capture:** Approved "About us" paragraph, short and long. Store verbatim.

**Ask:** Do you have an approved "About us" boilerplate, the standard paragraph that closes press releases or sits on LinkedIn and in the website footer? Ask for the short version (one or two sentences) and the long version (a full paragraph). Take both verbatim. If there is only one, record it and leave the other empty. Then ask whether there is standard legal boilerplate (disclaimers, forward-looking statements, a copyright line) and put that in the voice record's disclaimers. Other approved reusable copy blocks become messaging_asset records of kind boilerplate.

```yaml
boilerplate:
  short: Sample text
  long: Sample text
```

### `industries`

**Capture:** Industries the company itself operates in.

**Ask:** One item per line. Keep each item whole.

**Check first:** `icp.firmographics.industries[]`. If the vault already holds an answer, offer it instead of asking. `python -m tools.prefill` lists them.

```yaml
industries:
- Sample text
```

### `strategic_priorities`

**Capture:** What the company is focused on this year, as the go-to-market team understands it.

**Ask:** One item per line. Keep each item whole.

```yaml
strategic_priorities:
- Sample text
```

### `gtm_challenges`

**Capture:** The biggest go-to-market problems the company is working through.

**Ask:** One item per line. Keep each item whole.

```yaml
gtm_challenges:
- Sample text
```

### `sales_model`

**Capture:** Main way the company sells.

**Ask:** Pick one: product-led, sales-led, hybrid, channel, other.

```yaml
sales_model: product-led
```

### `regions`

**Capture:** Regions where the company sells or operates.

**Ask:** One item per line. Keep each item whole.

```yaml
regions:
- Sample text
```

### `help_docs_url`

**Capture:** Link to the public help documentation or knowledge base.

**Ask:** A short phrase.

```yaml
help_docs_url: https://example.com/sample
```

### `faq_url`

**Capture:** Link to one comprehensive FAQ document. Individual approved questions and answers belong in faq records.

**Ask:** A short phrase.

```yaml
faq_url: https://example.com/sample
```

### `locations`

**Capture:** Headquarters and branch offices. At most one headquarters. Each entry has a kind plus an address with a country, a link to a locations page, or both.

**Ask:** Collect one entry at a time with: kind (required), name, address, timezone, url, notes.

```yaml
locations:
- kind: headquarters
  name: Sample text
  address:
    street: Sample text
    city: Sample text
    region: Sample text
    postal_code: Sample text
    country: Sample text
  timezone: Sample text
  url: https://example.com/sample
  notes: Sample text
```

### `identifiers`

**Capture:** Registry and tax identifiers that disambiguate the legal entity. Matches schema.org duns, leiCode, naics, taxID, vatID, iso6523Code and globalLocationNumber.

**Ask:** Collect one entry at a time with: scheme (required), value (required).

```yaml
identifiers:
- scheme: duns
  value: Sample text
```

### `contact`

**Capture:** Public contact email and phone for the company as a whole, with country and area code on the phone. Matches schema.org contactPoint.

**Ask:** Collect one entry at a time with: email, telephone.

```yaml
contact:
  email: sample@example.com
  telephone: Sample text
```

### `facts`

**Capture:** Plain facts such as founding year or headcount band. Anything quoted publicly belongs in a stat record with a citation.

**Ask:** Collect one entry at a time with: label (required), value (required).

```yaml
facts:
- label: Sample text
  value: Sample text
```

### `visibility`

**Capture:** Who may see this record. Leave it out and the record is public. internal keeps the whole record out of public exports and out of tool outputs, and only an internal export includes it.

**Ask:** Pick one: public, internal.

```yaml
visibility: public
```

### `private_fields`

**Capture:** Names of this record's top-level fields that stay internal, such as pricing or feature_comparison. The rest of the record stays public. Held back from public exports and tool outputs. Use it when only part of a record is private.

**Ask:** One item per line. Keep each item whole.

```yaml
private_fields:
- Sample text
```

### `origin`

**Capture:** How the record was created. human typed it, agent drafted it from an interview, import came from a document or tool export.

**Ask:** Pick one: human, agent, import.

```yaml
origin: human
```

### `owner`

**Capture:** Role id that owns this record, from the roles list in context.yaml. Not a person.

**Ask:** Give the id of each `None` record. Create it first if it does not exist.

```yaml
owner: sample-id
```

### `answered_by`

**Capture:** Who supplied the answers, as free text. Filled in by the agent from the person it interviewed.

**Ask:** A short phrase.

```yaml
answered_by: Sample text
```

### `answered_on`

**Capture:** Date the answers were supplied (YYYY-MM-DD).

**Ask:** Format YYYY-MM-DD.

```yaml
answered_on: '2026-01-01'
```

### `sources`

**Capture:** Source records this record was built from. Required in practice when origin is import.

**Ask:** Give the id of each `source` record. Create it first if it does not exist.

```yaml
sources:
- sample-source
```

### `notes`

**Capture:** Free-text notes, open questions, or a conflict a second contributor raised.

**Ask:** A short paragraph. Prefer the company's own words.

```yaml
notes: Sample text
```
