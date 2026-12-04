# messaging_asset

Tier: advanced. Records live in `context-tier-3/messaging-assets/`, one note per record.

Approved copy that exists today, such as an email, ad, script, one-pager or boilerplate block. Tools use these as examples and reusable text.

Required to save a valid record: `body`, `id`, `kind`, `name`, `status`, `type`.

## Core fields

### `type`

Required.

**Capture:** Entity type marker.

**Ask:** Do not ask. The agent sets this.

```yaml
type: messaging_asset
```

### `kind`

Required.

**Capture:** Form the copy takes.

**Ask:** Pick one: email, ad, landing-page, social, sales-script, one-pager, boilerplate, other.

```yaml
kind: email
```

### `body`

Required.

**Capture:** The copy itself. Store verbatim.

**Ask:** A short paragraph. Prefer the company's own words.

```yaml
body: Sample text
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

### `channel`

**Capture:** Where it runs, such as email, paid social or a sales call.

**Ask:** A short phrase.

```yaml
channel: Sample text
```

### `offerings`

**Capture:** Offerings the copy covers.

**Ask:** Give the id of each `offering` record. Create it first if it does not exist.

```yaml
offerings:
- sample-offering
```

### `personas`

**Capture:** Personas the copy is written for.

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
