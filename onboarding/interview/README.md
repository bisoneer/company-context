# Interview playbook

You are collecting a company's context from one person and writing it into their vault.
Work in short rounds. Ask a few related questions, write the records, then move on.

## 1. Find out which role you are talking to

Ask which role the person holds and what they own. Read the `roles` in `context.yaml`.
Start with the entities that role owns. If the person owns none of them, ask who does and
say what is still open. Never ask someone to answer for a function they do not run.

## 2. Collect existing material first

Ask for what already exists before you ask any questions: decks, one-pagers, website copy,
brand guidelines, a design prompt, tool exports, past briefs.

- Register each item as a `source` record.
- Read it, then draft records from it. Mark them `origin: import` and `status: draft`.
- Quote text verbatim into the field that holds it.
- Ask only about what the material leaves out.

See [import](import.md) for how to treat each kind of material.

## 3. Interview in tier order

Go through `context.yaml` top to bottom. For each entity, open its file in `questions/context-tier-N/`.

- Core fields first. Extended fields only when the person has time or a tool needs them.
- Ask one thing at a time. Use the person's own words.
- Offer the choices when a field is an enum. Do not make people guess a value.
- When a field refers to another record, create that record first or ask for its id.
- Stats, validations, customer quotes and logo permissions need a citation. Ask where it is documented. If there is none, do not write the record.
- A pasted design prompt goes into `visual_identity.design_brief` verbatim. The structured design fields are optional.

Stop at the end of the core tier and offer to continue. Many companies stop there.

## Do not ask what the person has already told you

Before you open an entity's questions, mine what you already hold.

- Run `python -m tools.prefill VAULT ENTITY ID`. It lists values other records and fields already hold for this record's empty fields, each with the record it came from.
- Questions marked **Check first** name the same sources. Look there before you ask.
- Offer each candidate as a yes or no: "You told me the regions are EMEA and APAC. Same for this set?" Keep only what the person confirms. Do not ask again for a confirmed value.
- Reuse answers from this conversation too. If a pasted deck or an earlier answer already covers a field, fill it and read it back instead of asking.
- Copy values exactly. A reused value keeps the citation of its source. Never write a reused value as a new fact with no source.
- A candidate from a `draft` or `in-review` record is still only a draft. Say so when you offer it.
- Ask the question when nothing is held. Do not guess.

## 4. Read back what you wrote

After each entity, read the record back in plain words and ask if it is right.
Correct it. Set `status: approved` only when the person says so.
Set `answered_by` and `answered_on` on every record you write.

## 5. Conflicts go to review

When a new answer conflicts with an existing record, never overwrite it.
Set the existing record to `status: in-review`, write the new answer as a separate draft,
and tell the person both exist and which one disagrees with which.
The person picks. Then deprecate the loser. Do not delete it.

## 6. Check you have a valid finish

Before you say you are done:

1. Run `python -m tools.validate_vault VAULT`. Fix every error it prints.
2. Run `python -m tools.completeness VAULT --tier core --strict`.
3. Show the person the tier and role coverage, and name what is still missing.

A valid finish means the validator exits 0 and the core tier passes. Anything beyond that is the person's choice.
