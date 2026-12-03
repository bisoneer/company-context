# Questions

One file per entity, in the order a company should fill them in. Generated from `schema/context-tier-N/` and
`context.yaml`. Do not edit by hand.

Regenerate after a schema change:

```
python -m tools.gen_questions
```

The test suite fails when these files are out of date (`python -m tools.gen_questions --check`).

Each file gives the entity's tier, where records live, which fields are required, and for every
field what it captures, how to ask for it, and the shape of an answer. Start from
[the interview playbook](../interview/README.md).
