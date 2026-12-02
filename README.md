# Company Context

One standard way to write down what a company is, who it sells to, and how it competes. Written once as interlinked markdown, then ported into whichever marketing tool asks for it.

Status: planned. The information architecture and skills below are not built yet.

## The problem

Every AI-enabled marketing and sales tool starts with the same intake. ZoomInfo, HockeyStack, Profound and plenty of others each ask for some version of:

- ideal customer profile (ICP)
- audiences and buyer personas
- products and solutions
- competitors
- positioning and messaging
- brand voice
- pricing and packaging
- proof points: customers, case studies, stats

Each tool words these questions differently, uses its own form, and stores the answers in its own place. Teams re-answer them from scratch every time. The answers drift apart, go stale, and nobody knows which copy is right.

## The idea

1. **Collect the questions.** Gather the context questions these tools ask and merge the overlap.
2. **Standardize an information architecture.** Define one set of notes, with fixed names, fields and links, that covers all of them.
3. **Keep it as a markdown vault.** Plain interlinked files that open cleanly in Obsidian, work in git, and can be read by any AI agent. One source of truth, with history.
4. **Build porting skills.** Each skill takes the vault and fills in one tool: it maps notes to that tool's fields, flags gaps, and produces the paste-ready or API-ready output.

## Proposed vault shape

Draft only. The real structure comes out of step 1. Each folder currently holds a placeholder README.

```
company-context/
  company/          what we are: overview, mission, facts, boilerplate
  products/         one note per product or solution
  icp/              firmographics, technographics, triggers, disqualifiers
  audiences/        one note per persona: role, goals, pains, objections
  competitors/      one note per competitor, plus comparison notes
  positioning/      value props, differentiators, messaging by audience
  voice/            tone, terminology, words to use and avoid
  proof/            customers, case studies, stats, each with a source
  channels/         where the audience is and what already works
  questions/        the intake-question map (see below)
```

Rules the notes will follow:

- One concept per note, linked with `[[wikilinks]]` instead of repeated text.
- Frontmatter on every note: type, owner, last reviewed, status.
- Every factual claim is traceable to a source note or an external link.
- A fact lives in exactly one note. Everything else links to it.

## Question map

`questions/` is the core of the project. Each note records one question that tools ask, such as "Who is your ideal customer?" or "Name your top competitors." It lists:

- the vault notes that answer it
- which tools ask it, and how each one words it
- format limits per tool: length, picklists, required or optional

This map is what lets one vault feed many tools, and it is how new tools get added.

## Porting skills

One skill per target tool, each reading the same vault:

| Target | Status |
|---|---|
| ZoomInfo | planned |
| HockeyStack | planned |
| Profound | planned |
| Others | added as the question map grows |

Each skill should:

- map vault notes to the tool's intake fields
- report which fields the vault can't answer yet
- never invent an answer to fill a gap
- output the result in the format the tool accepts: a paste-ready document, a CSV, or an API payload where one exists

## Roadmap

1. Collect the intake questions from the first three tools and from a wider sample.
2. Merge the overlap and draft the vault structure and note templates.
3. Fill in a sample vault using a fictional company.
4. Build the first porting skill, then the rest.
5. Document how to add a new tool.

## Scope

- No client or customer data in this repo. Samples use a fictional company.
- Tool names are references to the tools the skills will target. This project is not affiliated with any of them.
