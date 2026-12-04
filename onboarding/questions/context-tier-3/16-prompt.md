# prompt

Tier: advanced. Records live in `context-tier-3/prompts/`, one note per record.

A managed, reusable instruction for an AI tool, such as a design prompt, a writing prompt or an agent brief. The prompt holds instructions only. Brand facts live in other records and are pulled in through context_bindings so they never drift.

Required to save a valid record: `body`, `id`, `name`, `purpose`, `status`, `type`.

## Core fields

### `type`

Required.

**Capture:** Entity type marker.

**Ask:** Do not ask. The agent sets this.

```yaml
type: prompt
```

### `purpose`

Required.

**Capture:** What the prompt is for and when to use it, in one or two sentences.

**Ask:** A short paragraph. Prefer the company's own words.

```yaml
purpose: Sample text
```

### `body`

Required.

**Capture:** The prompt text. Use {{variable}} for inputs. Store verbatim when imported.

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

### `target_tools`

**Capture:** Tools or models the prompt is written for, such as a design tool or a chat assistant.

**Ask:** One item per line. Keep each item whole.

```yaml
target_tools:
- Sample text
```

### `inputs`

**Capture:** Variables the user fills in before running the prompt.

**Ask:** Collect one entry at a time with: name (required), description, required.

```yaml
inputs:
- name: Sample text
  description: Sample text
  required: true
```

### `context_bindings`

**Capture:** Records whose content is injected into the prompt at run time. Point at one record by type and id, or at a group with a selector such as status=approved.

**Ask:** Collect one entry at a time with: type (required), id, selector, fields.

```yaml
context_bindings:
- type: persona
  id: sample-persona
  selector: Sample text
  fields:
  - Sample text
```

### `output_expectations`

**Capture:** What a good result looks like, such as format, length and what to avoid.

**Ask:** A short paragraph. Prefer the company's own words.

```yaml
output_expectations: Sample text
```

### `examples`

**Capture:** Sample inputs or outputs that show the intent. Store verbatim.

**Ask:** One item per line. Keep each item whole.

```yaml
examples:
- Sample text
```

### `version`

**Capture:** Label for this revision of the prompt, such as "2". Git holds the history.

**Ask:** A short phrase.

```yaml
version: Sample text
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
