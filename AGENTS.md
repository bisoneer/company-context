# Agent instructions

This repo is structure only: schemas, a question bank and checking tools. It holds no company data.
Company records live in a separate vault that belongs to the company. Never write a company's
facts, names or numbers into this repo. `context/company-name/` is an empty placeholder that shows the shape of a vault. Leave it empty.

## What you are here to do

Interview a person, fill in their company context as records in their vault, and check the result.
The records are plain markdown notes with YAML front matter. One schema per entity type sits in `schema/context-tier-N/`.

## Steps

1. Read [the interview playbook](onboarding/interview/README.md) and follow it.
2. Read `context.yaml`. It lists every entity in the order to collect it, the tier of each, and the roles that own them.
3. For each entity, read its file in `onboarding/questions/context-tier-N/`. It says what to ask, how to ask it, and shows the shape of an answer.
4. Write one note per record into the vault, in the folder its question file names: `context-tier-N/<entity folder>/`, where N is 1 for core, 2 for recommended and 3 for advanced.
5. Run the checks below before you tell the person you are done.

## Checks

Run from the root of this repo. Replace `VAULT` with the path to the company's vault.

```
python -m tools.validate_vault VAULT
python -m tools.completeness VAULT --tier core --strict
python -m tools.check_sources VAULT
```

`check_sources` fails when an imported record cites no source or an import report maps a record that does not cite its source. It warns about unused sources and pending conflicts.

`validate_vault` fails on bad fields, broken references and unknown owners. `completeness` reports
coverage by tier and by role. A vault is valid when `validate_vault` prints nothing and exits 0.
The core tier is done when `completeness --tier core --strict` exits 0.

## Reusing answers

Before you ask about an entity, run `python -m tools.prefill VAULT ENTITY ID`. It lists values the vault already holds for that record's empty fields, with the record each came from. Offer them as yes or no. Do not ask again for what the person confirms.

## Feeding a tool

To fill a tool from the vault, use its profile in `targets/profiles/` and run:

```
python -m tools.derive VAULT TOOL --target TARGET
```

The output lists each tool field, the values the vault holds for it with the record each came from, the required fields still empty, and any value that breaks a limit. It uses only approved or live public records, minus each record's `private_fields`. `--include-drafts` and `--include-internal` relax that. Reword the values for the tool yourself. Do not add facts the vault does not hold.

## Rules

- Tiers: core first (company, offering, icp, persona), then recommended, then advanced. Stop where the person stops.
- Store anything the person pasted verbatim: prompts, quotes, copy, answers. Do not rewrite it.
- Never invent a fact, number, quote or citation. If the person does not know, leave the field out.
- Stats, validations, quotes and logo permissions need a citation. No citation, no record.
- Never overwrite an existing record with a conflicting answer. See the playbook.
- The person decides what is true. You write it down.

## Layout

| Path | What it holds |
|---|---|
| `onboarding/` | Everything used to collect a company's context: `interview/` (the playbook agents follow) and `questions/` (generated question bank, one file per entity) |
| `schema/` | One JSON Schema per entity, grouped in `context-tier-1/`, `context-tier-2/` and `context-tier-3/` like a vault, plus `common.schema.yaml` for shared definitions |
| `context.yaml` | Entity order, tiers, roles |
| `targets/` | Everything about the tools a vault feeds: `profiles/` (what each tool accepts and which schema paths fill it) and `research/` (vendor research the schemas were derived from) |
| `examples/` | A worked example vault, also used as a test fixture |
| `tools/` | Validator, completeness report, source check, question generator, prefill, tool profile checker, derive, privacy check |
