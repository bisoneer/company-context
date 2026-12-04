# offer

Tier: recommended. Records live in `context-tier-2/offers/`, one note per record.

A deal or entry point the company puts in front of a buyer, such as a trial, demo, audit, discount or gated content. It is not the product itself. One record per offer.

Required to save a valid record: `id`, `name`, `status`, `summary`, `type`.

## Core fields

### `type`

Required.

**Capture:** Entity type marker.

**Ask:** Do not ask. The agent sets this.

```yaml
type: offer
```

### `summary`

Required.

**Capture:** What the buyer gets and what they do to get it, in a sentence or two.

**Ask:** A short paragraph. Prefer the company's own words.

```yaml
summary: Sample text
```

### `kind`

**Capture:** Kind of offer.

**Ask:** Pick one: trial, demo, audit, assessment, discount, content, event, pilot, other.

```yaml
kind: trial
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

### `terms`

**Capture:** Conditions, limits and eligibility, such as length, price, seats or who qualifies.

**Ask:** A short paragraph. Prefer the company's own words.

```yaml
terms: Sample text
```

### `call_to_action`

**Capture:** The action the buyer takes and where, such as "Book a 30 minute audit". Store verbatim.

**Ask:** A short phrase.

```yaml
call_to_action: Sample text
```

### `url`

**Capture:** Public page where the buyer claims the offer.

**Ask:** A short phrase.

```yaml
url: https://example.com/sample
```

### `expires`

**Capture:** Date the offer ends (YYYY-MM-DD). Leave empty for an evergreen offer.

**Ask:** Format YYYY-MM-DD.

```yaml
expires: '2026-01-01'
```

### `offerings`

**Capture:** Offerings this offer applies to. Leave empty for company-wide offers.

**Ask:** Give the id of each `offering` record. Create it first if it does not exist.

```yaml
offerings:
- sample-offering
```

### `personas`

**Capture:** Personas this offer is aimed at.

**Ask:** Give the id of each `persona` record. Create it first if it does not exist.

```yaml
personas:
- sample-persona
```

### `icp`

**Capture:** ICP records this offer is aimed at.

**Ask:** Give the id of each `icp` record. Create it first if it does not exist.

```yaml
icp:
- sample-icp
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
