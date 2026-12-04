# rule

Tier: recommended. Records live in `context-tier-2/rules/`, one note per record.

A guardrail an agent or a tool must follow when it acts for the company, such as who never to contact, what needs approval or what compliance requires. Writing style, banned words, claims and disclaimers belong in voice, not here. One record per rule.

Required to save a valid record: `id`, `name`, `statement`, `status`, `type`.

## Core fields

### `type`

Required.

**Capture:** Entity type marker.

**Ask:** Do not ask. The agent sets this.

```yaml
type: rule
```

### `statement`

Required.

**Capture:** The rule in one sentence, such as "Never contact government email domains."

**Ask:** A short paragraph. Prefer the company's own words.

```yaml
statement: Sample text
```

### `kind`

**Capture:** What sort of rule. exclusion bars an audience or account. approval means a person signs off first.

**Ask:** Pick one: do, dont, compliance, exclusion, approval.

```yaml
kind: do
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

### `severity`

**Capture:** must is never broken. should is the default and may bend with a stated reason.

**Ask:** Pick one: must, should.

```yaml
severity: must
```

### `rationale`

**Capture:** Why the rule exists, such as a law, a contract or a past incident.

**Ask:** A short paragraph. Prefer the company's own words.

```yaml
rationale: Sample text
```

### `channels`

**Capture:** Channels the rule applies to. Leave empty when it applies everywhere.

**Ask:** Pick any of: web, decks, ads, print, social, events, other.

```yaml
channels:
- web
```

### `offerings`

**Capture:** Offerings the rule applies to. Leave empty for company-wide rules.

**Ask:** Give the id of each `offering` record. Create it first if it does not exist.

```yaml
offerings:
- sample-offering
```

### `personas`

**Capture:** Personas the rule applies to.

**Ask:** Give the id of each `persona` record. Create it first if it does not exist.

```yaml
personas:
- sample-persona
```

### `icp`

**Capture:** ICP records the rule applies to.

**Ask:** Give the id of each `icp` record. Create it first if it does not exist.

```yaml
icp:
- sample-icp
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
