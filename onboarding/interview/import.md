# Importing existing material

Use this when the person already has answers written down somewhere. Import first, interview second.

## Rules for every import

- Register the item as a `source` record. Set `kind`, `location` and `retrieved`. Add a `hash` for files.
- Imported records get `origin: import` and `status: draft`.
- Keep wording verbatim. Do not summarize text into a field that expects the company's own words.
- Never import credentials, API keys or personal data. Skip them and tell the person.
- Cite the source on any stat, validation or quote that came from it, using the `citation` field.
- If the material contradicts an existing record, follow the conflict rule in the [playbook](README.md).

## By kind of material

| Material | Where it goes |
|---|---|
| Website or deck copy | `company`, `offering`, `positioning`, `messaging_asset` |
| Customer or persona research | `persona`, `icp`, `buying_group`, `journey` |
| Brand guidelines | `voice`, `glossary`, `visual_identity` |
| A pasted design prompt | `visual_identity.design_brief`, stored verbatim |
| A prompt the team already uses | `prompt`, with `body` verbatim and any brand facts moved into bindings |
| Case studies and approvals | `customer_quote`, `logo_permission`, with the approval as the citation |
| Numbers with a published source | `stat`, with `value`, `unit`, `as_of` and `citation` |
| Analyst reports, awards, reviews | `validation` |
| A tool's context or settings export | The matching entities, with the export registered as a `source` of kind `tool-export` |
| Questions buyers ask | `faq`, or `tracking_prompt_set` when they are queries to track in an AI-visibility tool |

## Write an import report

For each source, write one `import_report` record:

- `mapped`: every record you created or updated, with the fields that came from the source.
- `unmapped`: material that fit nowhere, quoted verbatim, with the reason.
- `conflicts`: every disagreement with an existing record, `resolution: pending` until the person decides.

Then run `python -m tools.check_sources VAULT`. It checks that every mapped record cites the source.

## After importing

Read each draft back to the person. Imports are a starting point, not an answer.
Then run the interview for whatever is still empty.
