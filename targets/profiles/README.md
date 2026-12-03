# Tool profiles

One file per tool, named `<tool>.profile.yaml`. Each lists what the tool accepts as company
context and which schema paths fill each field. The shape is in `profile.schema.yaml`.

A profile has:

- `targets`: the places in the tool that take context (a form, a free-text box, a file upload, an API). Each names its `write_mode`: `overwrite`, `propose`, `api` or `paste`.
- `fields`: every input in that target, with its type, whether it is required, its limits, and `maps_to`, the schema paths that fill it.
- An `unmapped_reason` on any field that no schema path can fill. Operational settings and tool-generated output land here.

Profiles come from the notes in `research/`. Each names the note it was built from and when it was verified.

Check them:

```
python -m tools.profile
python -m tools.profile --coverage
```

The first checks the shape, that every path exists and that every unmapped field has a reason.
The second also lists schema paths no tool asks for. That list is information. Agents use paths
that tools do not.

To add a tool: write the research note first, then the profile. A profile with no research note fails the check.
