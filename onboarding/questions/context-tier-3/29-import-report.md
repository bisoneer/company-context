# import_report

Tier: advanced. Records live in `context-tier-3/import-reports/`, one note per record.

What happened when one source was imported. Lists the records made from it, the material that did not fit anywhere, and any conflict with a record that already existed. One report per import.

Required to save a valid record: `id`, `mapped`, `name`, `source`, `status`, `type`.

## Core fields

### `type`

Required.

**Capture:** Entity type marker.

**Ask:** Do not ask. The agent sets this.

```yaml
type: import_report
```

### `source`

Required.

**Capture:** The source record that was imported.

**Ask:** Give the id of each `source` record. Create it first if it does not exist.

```yaml
source: sample-source
```

### `mapped`

Required.

**Capture:** Records created or updated from the source, each with the fields that came from it.

**Ask:** Collect one entry at a time with: type (required), id (required), fields.

```yaml
mapped:
- type: persona
  id: sample-persona
  fields:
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

### `unmapped`

**Capture:** Material in the source that did not fit any entity, with why. Quote it verbatim.

**Ask:** Collect one entry at a time with: item (required), reason (required).

```yaml
unmapped:
- item: Sample text
  reason: Sample text
```

### `conflicts`

**Capture:** Places where the source disagreed with a record that already existed, and how the person resolved each.

**Ask:** Collect one entry at a time with: type (required), id (required), summary (required), resolution (required).

```yaml
conflicts:
- type: persona
  id: sample-persona
  summary: Sample text
  resolution: pending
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
