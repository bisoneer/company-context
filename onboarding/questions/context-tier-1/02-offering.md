# offering

Tier: core. Records live in `context-tier-1/offerings/`, one note per record.

One product, solution, service or sales play. One record per offering.

Required to save a valid record: `availability`, `id`, `name`, `status`, `summary`, `type`.

## Core fields

### `type`

Required.

**Capture:** Entity type marker.

**Ask:** Do not ask. The agent sets this.

```yaml
type: offering
```

### `summary`

Required.

**Capture:** One or two sentences on what it is and who it is for.

**Ask:** A short paragraph. Prefer the company's own words.

```yaml
summary: Sample text
```

### `availability`

Required.

**Capture:** Release stage. ga is generally available.

**Ask:** Pick one: ga, beta, roadmap.

```yaml
availability: ga
```

### `capabilities`

**Capture:** What the offering does, in buyer terms. The key capabilities, not a feature dump.

**Ask:** One item per line. Keep each item whole.

```yaml
capabilities:
- Sample text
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

### `kind`

**Capture:** Type of offering.

**Ask:** Pick one: product, solution, service, sales-play.

```yaml
kind: product
```

### `url`

**Capture:** Public page for this offering.

**Ask:** A short phrase.

```yaml
url: https://example.com/sample
```

### `features`

**Capture:** Specific features, more granular than capabilities.

**Ask:** One item per line. Keep each item whole.

```yaml
features:
- Sample text
```

### `integrations`

**Capture:** Products and platforms it connects with.

**Ask:** One item per line. Keep each item whole.

```yaml
integrations:
- Sample text
```

### `certifications`

**Capture:** Compliance frameworks and certifications it holds. Cite them with a validation record.

**Ask:** One item per line. Keep each item whole.

```yaml
certifications:
- Sample text
```

### `use_cases`

**Capture:** Named scenarios where the offering is used, each tied to the personas it serves.

**Ask:** Collect one entry at a time with: name (required), summary (required), personas.

```yaml
use_cases:
- name: Sample text
  summary: Sample text
  personas:
  - sample-persona
```

### `pricing`

**Capture:** How it is priced and packaged. Describe the model, not a confidential price list.

**Ask:** Collect one entry at a time with: model, summary, trial.

```yaml
pricing:
  model: subscription
  summary: Sample text
  trial: Sample text
```

### `personas`

**Capture:** Personas this offering is sold to.

**Ask:** Give the id of each `persona` record. Create it first if it does not exist.

**Check first:** `persona.offerings[]` (records that point here). If the vault already holds an answer, offer it instead of asking. `python -m tools.prefill` lists them.

```yaml
personas:
- sample-persona
```

### `competitors`

**Capture:** Competitors this offering is most often compared with.

**Ask:** Give the id of each `competitor` record. Create it first if it does not exist.

**Check first:** `competitor.offerings[]` (records that point here). If the vault already holds an answer, offer it instead of asking. `python -m tools.prefill` lists them.

```yaml
competitors:
- sample-competitor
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
