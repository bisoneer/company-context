# quote

Tier: advanced. Records live in `context-tier-3/quotes/`, one note per record.

A statement about the company from a customer, the press, an analyst or a partner. The citation is the evidence that the speaker said it, and for customers that they approved its use. One record per quote.

Required to save a valid record: `citation`, `id`, `kind`, `name`, `quote`, `status`, `type`.

## Core fields

### `type`

Required.

**Capture:** Entity type marker.

**Ask:** Do not ask. The agent sets this.

```yaml
type: quote
```

### `kind`

Required.

**Capture:** Who said it. customer quotes need approval before use. media and analyst quotes are published, so the citation is the article or report.

**Ask:** Pick one: customer, media, analyst, partner, other.

```yaml
kind: customer
```

### `quote`

Required.

**Capture:** The exact words said. Store verbatim.

**Ask:** A short paragraph. Prefer the company's own words.

```yaml
quote: Sample text
```

### `citation`

Required.

**Capture:** Evidence of the approval, such as the signed approval email or the published case study.

**Ask:** Ask where it is documented. Take a registered source id, a URL or a document name, plus the date and where in it.

```yaml
citation:
  source: sample-source
  url: https://example.com/sample
  document: Sample text
  dated: '2026-01-01'
  locator: Sample text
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

### `speaker_title`

**Capture:** The speaker's job title, which is how a customer quote is attributed.

**Ask:** A short phrase.

```yaml
speaker_title: Sample text
```

### `publication`

**Capture:** Outlet or firm that published a media or analyst quote.

**Ask:** A short phrase.

```yaml
publication: Sample text
```

### `customer`

**Capture:** Customer company name, as it may be shown. Omit when the customer must stay anonymous.

**Ask:** A short phrase.

```yaml
customer: Sample text
```

### `speaker_name`

**Capture:** Speaker's name, when they allowed it to be shown.

**Ask:** A short phrase.

```yaml
speaker_name: Sample text
```

### `approval_ref`

**Capture:** Separate pointer to the approval record when it differs from the citation.

**Ask:** Ask where it is documented. Take a registered source id, a URL or a document name, plus the date and where in it.

```yaml
approval_ref:
  source: sample-source
  url: https://example.com/sample
  document: Sample text
  dated: '2026-01-01'
  locator: Sample text
```

### `permitted_channels`

**Capture:** Where the quote may be used. Empty means ask first.

**Ask:** Pick any of: web, decks, ads, print, social, events, other.

```yaml
permitted_channels:
- web
```

### `offerings`

**Capture:** Offerings the quote talks about.

**Ask:** Give the id of each `offering` record. Create it first if it does not exist.

```yaml
offerings:
- sample-offering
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
