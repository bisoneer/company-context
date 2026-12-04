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
5. **Generate shared context for AI agents.** The same vault also produces a compact context file for the agent you work with, such as Claude, Grok or Hermes, so every agent starts with the same facts about the company.

## Repo layout

The repo and a vault share one grouping: `context-tier-1/` is core, `context-tier-2/` is recommended
and `context-tier-3/` is advanced. The schema and the question bank use it too, so an entity sits in
the same tier folder everywhere. The loader refuses a schema in the wrong tier folder.

```
company-context/
  README.md           what this is and how it is laid out
  AGENTS.md           the entry point an agent reads first
  context.yaml        entity order, tiers and roles
  LICENSE
  onboarding/         how a company's context gets collected
    interview/          the playbook an agent follows to interview a person
    questions/          the generated question bank, one file per entity
      context-tier-1/
      context-tier-2/
      context-tier-3/
  schema/             one schema per entity: the structure the context is written in
    common.schema.yaml  definitions shared by every schema
    context-tier-1/
    context-tier-2/
    context-tier-3/
  skills/             agent skills: setup, intake, transpose and exports
  targets/            the tools a vault feeds
    profiles/           what each tool accepts and which schema paths fill it
    research/           the vendor research the profiles came from
  context/            placeholder: the folder tree a built company vault has (company-name/)
  examples/           worked example vaults, also test fixtures
  tools/              validator, completeness, prefill, derive and the other checks
  tests/              the test suite
  hooks/              the pre-commit privacy hook
  .github/            CI
```

## Vault layout

A company's records live in their own vault, grouped by tier. The tier of each entity comes from
its schema, and the validator enforces the folder.

```
<company-slug>/
  <slug>-context.md   top hub note; every folder has a hub named <slug>-<folder>.md
  sources/            raw/ holds files as received, src-*.md notes record where each came from
  context-tier-1/     core: company, icps, offerings, personas
  context-tier-2/     recommended: competitors, glossary, positioning, stats, voice, offers, rules and the like
  context-tier-3/     advanced: quotes, faqs, reports, initiatives, messaging-assets, visual-identity and the like
  skills/<dept>/      procedures shared across the organization: sales, marketing, customer-success, one folder per skill with a SKILL.md
  transpose/<tool>/   one folder per tool the context is fitted to
  export/public/      llms.txt, ai-instructions.md, okf/, cleared for the public
  export/internal/    okf/ only, for internal use, never published
```

`context/company-name/` in this repo is the empty placeholder for that shape. `python -m tools.scaffold <dir>` makes a copy. `sources/raw`, `skills`, `transpose` and `export` hold files, not records, and the validators skip them. `reports/` holds insights an agent builds from the context, such as a competitive analysis or a last-30-days scan. Each report is a markdown note with a `stale_after` date, because reports decay.

**Scope.** This project covers customer acquisition and retention, so `skills/` has three departments: sales, marketing and customer-success. Support, IT, HR, finance and engineering are out of scope.

**Public by default.** A record with no `visibility` is public. Mark the private parts. `visibility: internal` keeps a whole record out of public exports and tool outputs. `private_fields: [pricing]` hides named top-level fields and leaves the rest of the record public. Pricing is the usual one, and sometimes competitor detail. `export/internal/okf/` carries everything.

Each entity has one folder under its tier, for example `context-tier-1/personas/`. One concept per
note, linked by id. A fact lives in exactly one note.

## Question map

`onboarding/questions/` is the core of the project. Each note records one question that tools ask, such as "Who is your ideal customer?" or "Name your top competitors." It lists:

- the vault notes that answer it
- which tools ask it, and how each one words it
- format limits per tool: length, picklists, required or optional

This map is what lets one vault feed many tools, and it is how new tools get added.

## Skills

Four skills in `skills/` drive this repo from a conversation. Each is one `SKILL.md` that loads in Claude, Hermes or any agent that reads the format.

| Skill | What it does |
|---|---|
| `company-context-setup` | Clones this repo over HTTPS, installs the tools, runs the tests, links the skills and makes a vault folder outside the repo. |
| `company-context-intake` | Takes your home page, docs, comparisons, FAQs, decks, messaging and social links. Drafts as much of the vault as it can and hands it to you to approve and edit. Conflicts go to review. |
| `company-context-transpose` | Loads the vault into any tool. The agent learns what the tool accepts, maps it to the schema, and builds `transpose/<tool>/` with every value fitted to the tool's limits. No tool is built in. |
| `company-context-exports` | Writes `llms.txt`, an AI-instructions file or an OKF bundle with `python -m tools.exports`. |

Install by linking a skill folder into your agent's skills directory, for example `ln -s "$PWD/skills/company-context-intake" ~/.claude/skills/company-context-intake`.

Transpose output lands beside your vault, never inside it and never in this repo. It can hold internal data.

## Agent context output

One output is not a form fill. It is a shared context pack for AI agents.

- **Source:** the same vault, with no second copy to maintain.
- **Shape:** a short, high-signal summary that fits in an agent's context: who the company is, ICP, audiences, products, competitors, voice, and the rules for what to claim. It links back to the full notes for depth.
- **Delivery:** each agent loads context its own way, so each gets its own export, such as an instructions file, a project knowledge upload or a system prompt. The exact file name and size limits per agent are unverified and get checked when each exporter is built.
- **Same rules as the tool skills:** report gaps, never invent facts, and regenerate when the vault changes so agents don't run on stale context.

## Roadmap

1. Collect the intake questions from the first three tools and from a wider sample.
2. Merge the overlap and draft the vault structure and note templates.
3. Fill in a sample vault using a fictional company.
4. Build the first porting skill, then the rest, including the agent context export.
5. Document how to add a new tool.

## Scope

- No client or customer data in this repo. Samples use a fictional company.
- Tool names are references to the tools the skills will target. This project is not affiliated with any of them.
