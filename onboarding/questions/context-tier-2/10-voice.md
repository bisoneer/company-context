# voice

Tier: recommended. Records live in `context-tier-2/voice/`, one note per record.

How the company sounds in writing. Brand voice, tone and style rules. One record per voice (a company usually has one).

Required to save a valid record: `id`, `name`, `status`, `summary`, `type`.

## Core fields

### `type`

Required.

**Capture:** Entity type marker.

**Ask:** Do not ask. The agent sets this.

```yaml
type: voice
```

### `summary`

Required.

**Capture:** The voice in a short paragraph that someone could write from.

**Ask:** A short paragraph. Prefer the company's own words.

```yaml
summary: Sample text
```

### `attributes`

**Capture:** Adjectives that describe the voice, each ideally with what it means in practice.

**Ask:** One item per line. Keep each item whole.

```yaml
attributes:
- Sample text
```

### `style_rules`

**Capture:** Concrete writing rules, such as sentence length, punctuation and formatting habits.

**Ask:** One item per line. Keep each item whole.

```yaml
style_rules:
- Sample text
```

### `banned_terms`

**Capture:** Words and phrases never to use.

**Ask:** One item per line. Keep each item whole.

```yaml
banned_terms:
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

### `preferred_terms`

**Capture:** Words to prefer, each optionally paired with the word it replaces.

**Ask:** Collect one entry at a time with: use (required), instead_of.

```yaml
preferred_terms:
- use: Sample text
  instead_of: Sample text
```

### `tone_by_audience`

**Capture:** How the tone shifts for each persona.

**Ask:** Collect one entry at a time with: persona (required), tone (required).

```yaml
tone_by_audience:
- persona: sample-persona
  tone: Sample text
```

### `approved_names`

**Capture:** Official spellings and capitalization of company, product and feature names.

**Ask:** Collect one entry at a time with: name (required), usage.

```yaml
approved_names:
- name: Sample text
  usage: Sample text
```

### `claims_policy`

**Capture:** Rules about what may be claimed, such as no unsupported superlatives or no named competitors.

**Ask:** One item per line. Keep each item whole.

```yaml
claims_policy:
- Sample text
```

### `disclaimers`

**Capture:** Standard disclaimers to attach in certain contexts. Store verbatim.

**Ask:** One item per line. Keep each item whole.

```yaml
disclaimers:
- Sample text
```

### `writing_samples`

**Capture:** Short passages that sound right. Store verbatim.

**Ask:** One item per line. Keep each item whole.

```yaml
writing_samples:
- Sample text
```

### `author_persona`

**Capture:** Who the writer is supposed to be, such as "a practitioner explaining to a peer".

**Ask:** A short paragraph. Prefer the company's own words.

```yaml
author_persona: Sample text
```

### `point_of_view`

**Capture:** The stance the company takes on its market, in a few sentences.

**Ask:** A short paragraph. Prefer the company's own words.

```yaml
point_of_view: Sample text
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
