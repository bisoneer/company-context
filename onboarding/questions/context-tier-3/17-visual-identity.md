# visual_identity

Tier: advanced. Records live in `context-tier-3/visual-identity/`, one note per record.

How the brand looks. Provide a pasted design prompt (design_brief), the structured design-system fields, or both. At least one of design_brief, color_tokens or type_styles is required.

Required to save a valid record: `id`, `name`, `status`, `type`.

## Core fields

### `type`

Required.

**Capture:** Entity type marker.

**Ask:** Do not ask. The agent sets this.

```yaml
type: visual_identity
```

### `design_brief`

**Capture:** The brand's design prompt or brief as free prose, such as the text given to a design tool. Store verbatim. Structured fields are optional when this is present.

**Ask:** A short paragraph. Prefer the company's own words.

```yaml
design_brief: Sample text
```

### `color_tokens`

**Capture:** The color palette, each color with its value and role, such as primary, background or accent.

**Ask:** Collect one entry at a time with: name (required), value (required), role, usage_notes.

```yaml
color_tokens:
- name: Sample text
  value: Sample text
  role: Sample text
  usage_notes: Sample text
```

### `type_styles`

**Capture:** Type styles such as headings, body and captions, with fonts and usage rules.

**Ask:** Collect one entry at a time with: name (required), font, size, weight, usage_notes.

```yaml
type_styles:
- name: Sample text
  font: Sample text
  size: Sample text
  weight: Sample text
  usage_notes: Sample text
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

### `overview`

**Capture:** The visual personality in a short paragraph.

**Ask:** A short paragraph. Prefer the company's own words.

```yaml
overview: Sample text
```

### `spacing_rules`

**Capture:** Spacing and grid rules.

**Ask:** One item per line. Keep each item whole.

```yaml
spacing_rules:
- Sample text
```

### `layout_rules`

**Capture:** Layout and component rules, such as page structure, buttons and cards.

**Ask:** One item per line. Keep each item whole.

```yaml
layout_rules:
- Sample text
```

### `logo_variants`

**Capture:** Own logo files and the rules for using each, such as minimum size and clear space.

**Ask:** Collect one entry at a time with: name (required), file, min_size, clear_space, backgrounds.

```yaml
logo_variants:
- name: Sample text
  file: Sample text
  min_size: Sample text
  clear_space: Sample text
  backgrounds:
  - Sample text
```

### `imagery_style`

**Capture:** Photography, illustration and icon style.

**Ask:** A short paragraph. Prefer the company's own words.

```yaml
imagery_style: Sample text
```

### `dos`

**Capture:** Things the design should always do.

**Ask:** One item per line. Keep each item whole.

```yaml
dos:
- Sample text
```

### `donts`

**Capture:** Things the design should never do.

**Ask:** One item per line. Keep each item whole.

```yaml
donts:
- Sample text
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
