# report

Tier: advanced. Records live in `context-tier-3/reports/`, one note per record.

An insight an agent built from the rest of the context and the outside world, such as a competitive analysis or a last-30-days scan. The record holds the summary and dates. The full report is the markdown body of the note. Reports decay, so each one says when it goes stale. One record per report.

Required to save a valid record: `as_of`, `id`, `kind`, `name`, `status`, `summary`, `type`.

## Core fields

### `type`

Required.

**Capture:** Entity type marker.

**Ask:** Do not ask. The agent sets this.

```yaml
type: report
```

### `kind`

Required.

**Capture:** What sort of report this is.

**Ask:** Pick one: competitive-analysis, market-scan, last-30-days, customer-research, win-loss, seo-audit, other.

```yaml
kind: competitive-analysis
```

### `summary`

Required.

**Capture:** The findings in a few sentences. The full report goes in the note body.

**Ask:** A short paragraph. Prefer the company's own words.

```yaml
summary: Sample text
```

### `as_of`

Required.

**Capture:** Date the facts in the report were gathered (YYYY-MM-DD).

**Ask:** Format YYYY-MM-DD.

```yaml
as_of: '2026-01-01'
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

### `stale_after`

**Capture:** Date after which the report should be re-run (YYYY-MM-DD). A last-30-days scan goes stale in weeks.

**Ask:** Format YYYY-MM-DD.

```yaml
stale_after: '2026-01-01'
```

### `generated_by`

**Capture:** Skill or agent that built the report, so it can be re-run.

**Ask:** A short phrase.

```yaml
generated_by: Sample text
```

### `competitors`

**Capture:** Competitors the report covers.

**Ask:** Give the id of each `competitor` record. Create it first if it does not exist.

```yaml
competitors:
- sample-competitor
```

### `offerings`

**Capture:** Offerings the report covers.

**Ask:** Give the id of each `offering` record. Create it first if it does not exist.

```yaml
offerings:
- sample-offering
```

### `personas`

**Capture:** Personas the report covers.

**Ask:** Give the id of each `persona` record. Create it first if it does not exist.

```yaml
personas:
- sample-persona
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
