# persona

Tier: core. Records live in `context-tier-1/personas/`, one note per record.

A buyer, user or influencer the company sells to. Describes people, where the ICP describes companies.

Required to save a valid record: `id`, `name`, `status`, `type`.

## Core fields

### `type`

Required.

**Capture:** Entity type marker.

**Ask:** Do not ask. The agent sets this.

```yaml
type: persona
```

### `summary`

**Capture:** Two or three sentences on who this person is and why they matter to a sale.

**Ask:** A short paragraph. Prefer the company's own words.

```yaml
summary: Sample text
```

### `function`

**Capture:** Department or discipline, such as security, marketing or finance.

**Ask:** A short phrase.

```yaml
function: Sample text
```

### `seniority`

**Capture:** Level in the organization.

**Ask:** Pick one: c-level, vp, director, manager, individual-contributor.

```yaml
seniority: c-level
```

### `titles`

**Capture:** Job titles this persona typically holds, used to match contacts and target lists.

**Ask:** One item per line. Keep each item whole.

```yaml
titles:
- Sample text
```

### `priorities`

**Capture:** What this person is measured on and trying to achieve this year.

**Ask:** One item per line. Keep each item whole.

```yaml
priorities:
- Sample text
```

### `pain_points`

**Capture:** Problems and frustrations that make them look for a solution.

**Ask:** One item per line. Keep each item whole.

```yaml
pain_points:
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

### `buying_role`

**Capture:** Part this persona plays in a purchase decision.

**Ask:** Pick one: economic-buyer, champion, technical-evaluator, influencer, end-user, blocker.

```yaml
buying_role: economic-buyer
```

### `jobs_to_be_done`

**Capture:** Tasks this person is trying to get done, in their own terms.

**Ask:** One item per line. Keep each item whole.

```yaml
jobs_to_be_done:
- Sample text
```

### `objections`

**Capture:** Objections this persona raises, each with the recommended response.

**Ask:** Collect one entry at a time with: objection (required), response (required).

```yaml
objections:
- objection: Sample text
  response: Sample text
```

### `messaging`

**Capture:** The message angle and tone that lands with this persona.

**Ask:** Collect one entry at a time with: angle, tone.

```yaml
messaging:
  angle: Sample text
  tone: Sample text
```

### `channels`

**Capture:** Where this persona pays attention, such as communities, events and publications.

**Ask:** One item per line. Keep each item whole.

```yaml
channels:
- Sample text
```

### `exclude_titles`

**Capture:** Titles that look similar but are not this persona, so targeting skips them.

**Ask:** One item per line. Keep each item whole.

```yaml
exclude_titles:
- Sample text
```

### `rank`

**Capture:** Priority order among personas. 1 is the most important.

**Ask:** A whole number.

```yaml
rank: 1
```

### `offerings`

**Capture:** Offerings this persona is a target for.

**Ask:** Give the id of each `offering` record. Create it first if it does not exist.

**Check first:** `offering.personas[]` (records that point here). If the vault already holds an answer, offer it instead of asking. `python -m tools.prefill` lists them.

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
