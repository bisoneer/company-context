# competitor

Tier: recommended. Records live in `context-tier-2/competitors/`, one note per record.

A rival company or alternative the buyer might choose instead. One record per competitor.

Required to save a valid record: `id`, `name`, `status`, `summary`, `type`.

## Core fields

### `type`

Required.

**Capture:** Entity type marker.

**Ask:** Do not ask. The agent sets this.

```yaml
type: competitor
```

### `summary`

Required.

**Capture:** Who they are, who they sell to and how buyers see them.

**Ask:** A short paragraph. Prefer the company's own words.

```yaml
summary: Sample text
```

### `website`

**Capture:** Competitor's primary website.

**Ask:** A short phrase.

```yaml
website: https://example.com/sample
```

### `differentiators`

**Capture:** Where we win against them, stated as how we differ.

**Ask:** One item per line. Keep each item whole.

```yaml
differentiators:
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

### `strengths`

**Capture:** What they do well. Be honest, since reps meet it in deals.

**Ask:** One item per line. Keep each item whole.

```yaml
strengths:
- Sample text
```

### `weaknesses`

**Capture:** Where they are weak, in terms a buyer would confirm.

**Ask:** One item per line. Keep each item whole.

```yaml
weaknesses:
- Sample text
```

### `category`

**Capture:** Category they compete in, such as direct, adjacent or status quo.

**Ask:** A short phrase.

```yaml
category: Sample text
```

### `landmines`

**Capture:** Questions or claims to plant early that expose their weak spots without naming them.

**Ask:** One item per line. Keep each item whole.

```yaml
landmines:
- Sample text
```

### `discovery_questions`

**Capture:** Questions to ask a buyer who is evaluating this competitor.

**Ask:** One item per line. Keep each item whole.

```yaml
discovery_questions:
- Sample text
```

### `objections`

**Capture:** Objections that come up against this competitor, each with the recommended response.

**Ask:** Collect one entry at a time with: objection (required), response (required).

```yaml
objections:
- objection: Sample text
  response: Sample text
```

### `feature_comparison`

**Capture:** Side-by-side on the capabilities buyers compare.

**Ask:** Collect one entry at a time with: capability (required), us, them.

```yaml
feature_comparison:
- capability: Sample text
  us: Sample text
  them: Sample text
```

### `offerings`

**Capture:** Our offerings this competitor goes up against.

**Ask:** Give the id of each `offering` record. Create it first if it does not exist.

**Check first:** `offering.competitors[]` (records that point here). If the vault already holds an answer, offer it instead of asking. `python -m tools.prefill` lists them.

```yaml
offerings:
- sample-offering
```

### `rank`

**Capture:** Priority order among competitors. 1 is the one met most often.

**Ask:** A whole number.

```yaml
rank: 1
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
