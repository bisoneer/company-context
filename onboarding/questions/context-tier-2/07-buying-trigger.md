# buying_trigger

Tier: recommended. Records live in `context-tier-2/buying-triggers/`, one note per record.

An event that pushes a company or person into the market to buy. One record per trigger.

Required to save a valid record: `id`, `name`, `statement`, `status`, `type`.

## Core fields

### `type`

Required.

**Capture:** Entity type marker.

**Ask:** Do not ask. The agent sets this.

```yaml
type: buying_trigger
```

### `statement`

Required.

**Capture:** The event in one sentence, such as "A new executive takes over the function."

**Ask:** A short paragraph. Prefer the company's own words.

```yaml
statement: Sample text
```

### `category`

**Capture:** Kind of event.

**Ask:** Pick one: leadership-change, funding, regulatory, incident, expansion, tech-change, other.

```yaml
category: leadership-change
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

### `detection`

**Capture:** How a team spots this event, such as the data source or the sign to watch for.

**Ask:** A short paragraph. Prefer the company's own words.

```yaml
detection: Sample text
```

### `why_it_matters`

**Capture:** Why the event makes the buyer act, and what they need once it happens.

**Ask:** A short paragraph. Prefer the company's own words.

```yaml
why_it_matters: Sample text
```

### `icp`

**Capture:** ICP records this trigger applies to.

**Ask:** Give the id of each `icp` record. Create it first if it does not exist.

```yaml
icp:
- sample-icp
```

### `personas`

**Capture:** Personas who feel this trigger.

**Ask:** Give the id of each `persona` record. Create it first if it does not exist.

```yaml
personas:
- sample-persona
```

### `offerings`

**Capture:** Offerings this trigger creates demand for.

**Ask:** Give the id of each `offering` record. Create it first if it does not exist.

```yaml
offerings:
- sample-offering
```

### `signals`

**Capture:** Intent topics that show up when this trigger is in play.

**Ask:** Give the id of each `intent_topic` record. Create it first if it does not exist.

```yaml
signals:
- sample-intent-topic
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
