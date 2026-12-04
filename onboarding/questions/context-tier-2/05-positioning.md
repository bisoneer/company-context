# positioning

Tier: recommended. Records live in `context-tier-2/positioning/`, one note per record.

How the company or an offering is positioned in the market. One record for the company, plus one per offering if they differ.

Required to save a valid record: `id`, `name`, `status`, `type`, `value_proposition`.

## Core fields

### `type`

Required.

**Capture:** Entity type marker.

**Ask:** Do not ask. The agent sets this.

```yaml
type: positioning
```

### `value_proposition`

Required.

**Capture:** The core promise to the buyer in one or two sentences.

**Ask:** A short paragraph. Prefer the company's own words.

```yaml
value_proposition: Sample text
```

### `differentiation_statements`

**Capture:** Plain statements of how the company is different from alternatives.

**Ask:** One item per line. Keep each item whole.

```yaml
differentiation_statements:
- Sample text
```

### `pillars`

**Capture:** The three or four themes all messaging hangs on, each with its proof points.

**Ask:** Collect one entry at a time with: name (required), statement (required), proof_points.

```yaml
pillars:
- name: Sample text
  statement: Sample text
  proof_points:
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

### `messaging_by_audience`

**Capture:** The message adjusted for each persona.

**Ask:** Collect one entry at a time with: persona (required), message (required).

```yaml
messaging_by_audience:
- persona: sample-persona
  message: Sample text
```

### `messaging_by_offering`

**Capture:** The message adjusted for each offering.

**Ask:** Collect one entry at a time with: offering (required), message (required).

```yaml
messaging_by_offering:
- offering: sample-offering
  message: Sample text
```

### `taglines`

**Capture:** Approved short lines for headers and ads.

**Ask:** One item per line. Keep each item whole.

```yaml
taglines:
- Sample text
```

### `offering`

**Capture:** Set when this positioning covers one offering. Leave empty for company-level positioning.

**Ask:** Give the id of each `offering` record. Create it first if it does not exist.

```yaml
offering: sample-offering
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
