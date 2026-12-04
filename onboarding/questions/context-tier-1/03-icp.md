# icp

Tier: core. Records live in `context-tier-1/icps/`, one note per record.

The ideal customer profile, which describes the companies the business wants as customers. One record per profile. Use several when offerings or segments differ.

Required to save a valid record: `id`, `name`, `status`, `summary`, `type`.

## Core fields

### `type`

Required.

**Capture:** Entity type marker.

**Ask:** Do not ask. The agent sets this.

```yaml
type: icp
```

### `summary`

Required.

**Capture:** In a paragraph, which companies are the best fit and why they buy.

**Ask:** A short paragraph. Prefer the company's own words.

```yaml
summary: Sample text
```

### `segments`

**Capture:** Named slices of the market, such as an industry or size band, each ranked. This is where "end market" lives.

**Ask:** Collect one entry at a time with: name (required), tier, employee_range, revenue_range, industries, rank.

```yaml
segments:
- name: Sample text
  tier: core
  employee_range: Sample text
  revenue_range: Sample text
  industries:
  - Sample text
  rank: 1
```

### `firmographics`

**Capture:** Company-level attributes of a good fit across all segments.

**Ask:** Collect one entry at a time with: employee_range, revenue_range, industries, geographies, company_types.

```yaml
firmographics:
  employee_range: Sample text
  revenue_range: Sample text
  industries:
  - Sample text
  geographies:
  - Sample text
  company_types:
  - Sample text
```

### `disqualifiers`

**Capture:** Traits that make a company a bad fit, so targeting and scoring exclude it.

**Ask:** One item per line. Keep each item whole.

```yaml
disqualifiers:
- Sample text
```

### `personas`

**Capture:** Personas to reach inside these companies.

**Ask:** Give the id of each `persona` record. Create it first if it does not exist.

```yaml
personas:
- sample-persona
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

### `fit_signals`

**Capture:** Observable signs that a company is a strong fit, beyond firmographics.

**Ask:** One item per line. Keep each item whole.

```yaml
fit_signals:
- Sample text
```

### `technographics`

**Capture:** Technologies a good-fit company uses or lacks.

**Ask:** One item per line. Keep each item whole.

```yaml
technographics:
- Sample text
```

### `offerings`

**Capture:** Offerings this profile applies to. Leave empty if it covers everything.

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
