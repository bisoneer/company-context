# validation

Tier: recommended. Records live in `context-tier-2/validations/`, one note per record.

Third-party proof that backs the company, such as an analyst ranking, award, certification, review-site score or press mention. Every record carries a citation.

Required to save a valid record: `citation`, `id`, `kind`, `name`, `source_name`, `status`, `type`.

## Core fields

### `type`

Required.

**Capture:** Entity type marker.

**Ask:** Do not ask. The agent sets this.

```yaml
type: validation
```

### `kind`

Required.

**Capture:** What sort of third-party proof this is.

**Ask:** Pick one: analyst, award, certification, review-site, press.

```yaml
kind: analyst
```

### `source_name`

Required.

**Capture:** Name of the third party that issued it.

**Ask:** A short phrase.

```yaml
source_name: Sample text
```

### `citation`

Required.

**Capture:** Where the third-party claim can be verified.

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

### `title`

**Capture:** Title of the report, award or certification.

**Ask:** A short phrase.

```yaml
title: Sample text
```

### `date`

**Capture:** Date it was issued (YYYY-MM-DD).

**Ask:** Format YYYY-MM-DD.

```yaml
date: '2026-01-01'
```

### `scope`

**Capture:** What it covers and what it does not, such as the category, region or product.

**Ask:** A short paragraph. Prefer the company's own words.

```yaml
scope: Sample text
```

### `attribution_wording`

**Capture:** The exact wording the third party requires when the claim is repeated. Store verbatim.

**Ask:** A short paragraph. Prefer the company's own words.

```yaml
attribution_wording: Sample text
```

### `offerings`

**Capture:** Offerings it applies to. Leave empty for company-wide proof.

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
