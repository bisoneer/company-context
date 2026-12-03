# stat

Tier: recommended. Records live in `context-tier-2/stats/`, one note per record.

An official number the company may quote. Every stat carries a citation and an as-of date. One record per number.

Required to save a valid record: `as_of`, `citation`, `id`, `name`, `statement`, `status`, `type`, `unit`, `value`.

## Core fields

### `type`

Required.

**Capture:** Entity type marker.

**Ask:** Do not ask. The agent sets this.

```yaml
type: stat
```

### `statement`

Required.

**Capture:** The approved sentence that uses the number, exactly as it may be quoted.

**Ask:** A short paragraph. Prefer the company's own words.

```yaml
statement: Sample text
```

### `value`

Required.

**Capture:** The number itself as written, such as "50", "2.1M" or "99.9".

**Ask:** A short phrase.

```yaml
value: Sample text
```

### `unit`

Required.

**Capture:** What the number counts, such as percent, customers or hours.

**Ask:** A short phrase.

```yaml
unit: Sample text
```

### `as_of`

Required.

**Capture:** Date the number was true (YYYY-MM-DD).

**Ask:** Format YYYY-MM-DD.

```yaml
as_of: '2026-01-01'
```

### `citation`

Required.

**Capture:** Where the number comes from. Point at a registered source, a URL or a named document.

**Ask:** Ask where it is documented. Take a registered source id, a URL or a document name, plus the date and where in it.

```yaml
citation:
  source: sample-source
  url: https://example.com/sample
  document: Sample text
  dated: '2026-01-01'
  locator: Sample text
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

### `scope`

**Capture:** What the number covers and what it does not, such as "across enterprise customers".

**Ask:** A short paragraph. Prefer the company's own words.

```yaml
scope: Sample text
```

### `offerings`

**Capture:** Offerings the number applies to. Leave empty for company-wide numbers.

**Ask:** Give the id of each `offering` record. Create it first if it does not exist.

```yaml
offerings:
- sample-offering
```

### `expires`

**Capture:** Date after which the number must be refreshed or retired.

**Ask:** Format YYYY-MM-DD.

```yaml
expires: '2026-01-01'
```

### `visibility`

**Capture:** Who may see this record in an exported bundle. internal stays in the company. shareable may go to partners and vendors. public may be published.

**Ask:** Pick one: internal, shareable, public.

```yaml
visibility: internal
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
