# tracking_prompt_set

Tier: advanced. Records live in `context-tier-3/tracking-prompt-sets/`, one note per record.

Questions a buyer might ask an AI assistant, used by AI-visibility tools to track how the brand shows up. These are search queries, not instructions. For instructions to an AI tool use the prompt entity.

Required to save a valid record: `id`, `name`, `prompts`, `status`, `type`.

## Core fields

### `type`

Required.

**Capture:** Entity type marker.

**Ask:** Do not ask. The agent sets this.

```yaml
type: tracking_prompt_set
```

### `prompts`

Required.

**Capture:** The questions to track, one per line.

**Ask:** One item per line. Keep each item whole.

```yaml
prompts:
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

### `purpose`

**Capture:** What this set is meant to measure.

**Ask:** A short paragraph. Prefer the company's own words.

```yaml
purpose: Sample text
```

### `tags`

**Capture:** Labels for grouping the prompts inside a tool.

**Ask:** One item per line. Keep each item whole.

```yaml
tags:
- Sample text
```

### `regions`

**Capture:** Locations to run the prompts from.

**Ask:** One item per line. Keep each item whole.

**Check first:** `company.regions[]`. If the vault already holds an answer, offer it instead of asking. `python -m tools.prefill` lists them.

```yaml
regions:
- Sample text
```

### `competitors`

**Capture:** Competitors to compare against in these prompts.

**Ask:** Give the id of each `competitor` record. Create it first if it does not exist.

```yaml
competitors:
- sample-competitor
```

### `offerings`

**Capture:** Offerings the prompts are about.

**Ask:** Give the id of each `offering` record. Create it first if it does not exist.

```yaml
offerings:
- sample-offering
```

### `personas`

**Capture:** Personas whose questions these are.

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
