---
name: company-context-intake
description: Use when a person wants to build or update their company context vault. Asks for their homepage, docs, FAQs, competitive comparisons, sales decks, messaging and social links, reads all of it, drafts as many records as the sources support, and has the person review, edit and approve. Never approves or overwrites on its own.
---

# Company context intake

The person gives you links and files. You read them and draft the vault. They review, edit and approve. They should type as little as possible. You do not decide what is true. The sources and the person do.

## Setup

1. Work from the root of the `company-context` repo (it has `tools/`, `schema/`, `onboarding/interview/`). If you are not in it, ask where it is, or use `company-context-setup`.
2. Read `AGENTS.md`, `onboarding/interview/README.md` and `onboarding/interview/import.md`. They win over this file. The per-entity questions are in `onboarding/interview/`.
3. Ask: "Where is the vault?" If there is none, ask for a path and the company name, create the empty directory, and nothing else. Folders appear when the first record is written.
4. Run `python -m tools.completeness <vault> --tier core` and tell the person in one line what exists and what is missing.

## Step 1: Ask for everything at once

Send one message. Say every item is optional and they should paste what exists:

1. Homepage and main product pages.
2. Technical docs, help center, API docs.
3. Competitive comparisons: battlecards, "vs" pages, analyst reports.
4. FAQs.
5. Sales pitch decks and one-pagers, as links or files.
6. How you talk about the company and product: messaging docs, brand voice guide, boilerplate, elevator pitch, press releases, case studies.
7. Social profiles: LinkedIn, X, YouTube, and any others.
8. Review and directory listings: G2, Capterra, TrustRadius, Trustpilot, Crunchbase, Wikipedia.

Tell them to say "that's all" when done. Ask once what must stay private. Everything is public unless marked. Pricing is the usual one, and sometimes competitor detail. Mark a whole record with `visibility: internal`. Mark part of a record with `private_fields: [pricing]`, naming its top-level fields. Never guess. Ask.

## Step 2: Read it all and save sources

Put each original file in `<vault>/sources/raw/` exactly as received. Write one `src-<id>.md` note per file or link in `<vault>/sources/`. Reports you build later (competitive analysis, last-30-days scans) go in `context-tier-3/reports/` as `report` records.

Source `kind` is one of `link`, `pdf`, `doc`, `tool-export`, `prompt-export`. For each item:

- **Link.** Fetch it with your page-fetch tool. Write a source record: id `src-<slug>`, `kind: link`, `location` the URL, `retrieved` today, `hash` the sha256 of the fetched text, `summary` one sentence, `status: draft`. Put the fetched text in the note body.
- **Homepage.** Also fetch same-site pages it links to for about, product, pricing and customers. One level deep, ten pages at most. Say which ones. Ask before fetching more.
- **Deck or document.** `kind: pdf` for PDFs, `kind: doc` for the rest, with `location` the path or URL. Extract the text with your document tools. If you cannot read it, or slides are images, say so and ask for the text.
- **Pasted text.** `kind: doc` with `location: pasted by <person> on <date>`.
- **Export from another tool.** `kind: tool-export`, or `prompt-export` for exported AI prompts.
- **Blocked page.** Social sites often refuse automated reads. Say so and ask the person to paste the About text. Never fill the gap from memory.

## Step 3: Draft everything the sources support

Read the schema for an entity before you draft it. Use only fields it defines. Draft core entities first, then recommended and advanced.

| Source | Fills |
|---|---|
| Homepage, about page | `company` (name, description, website, category), `offering` (one per product), `positioning`, `voice` |
| Technical docs, help center | `offering` details, `glossary`, `company.help_docs_url` |
| Competitive comparisons | `competitor` (with `feature_comparison`), `positioning` |
| FAQs | `faq` (one per question), `company.faq_url` when one page holds them all |
| Pitch decks | `positioning`, `icp`, `persona`, `stat`, `quote`, `messaging_asset`, `offering` |
| Legal or policy pages, compliance docs, sales playbooks | `rule` |
| Pricing page, promo pages, campaign landing pages | `offer` (trial, demo, audit, discount, gated content), `offering.pricing` |
| Messaging docs, boilerplate, press | `voice`, `messaging_asset`, `positioning`, `glossary` |
| Social profiles, listings | `company.profiles`: `platform`, `url`, `handle` |

`platform` is one of `linkedin`, `x`, `youtube`, `facebook`, `instagram`, `tiktok`, `github`, `reddit`, `discord`, `podcast`, `newsletter`, `wikipedia`, `wikidata`, `crunchbase`, `g2`, `capterra`, `trustradius`, `trustpilot`, `google-business-profile`, `apple-app-store`, `google-play`, `website`, `other`. The primary site goes in `website`, not in `profiles`.

Where the usual intake slots live, so nothing gets stored twice:

| Slot a tool asks for | Record or field |
|---|---|
| Products and services | `offering` |
| Value propositions | `positioning.value_proposition` |
| Messaging | `positioning`, `persona.messaging`, `messaging_asset` |
| Objections | `persona.objections`, `competitor.objections` |
| Rules | Writing rules: `voice` (`claims_policy`, `banned_terms`, `disclaimers`). Targeting: `icp.disqualifiers`, `persona.exclude_titles`. Everything else an agent must obey (compliance, approvals, who never to contact): `rule` |
| Signals | `buying_trigger`, `intent_topic` |
| Offers | `offer` |

Rules for drafting:

- Quote the source, don't invent. A field the sources do not support stays empty.
- Every record cites its sources in `sources`. Set `origin`: `import` when it came from a source, `agent` when you drafted it from the conversation (also set `answered_by` and `answered_on`), `human` when the person typed it.
- Before you ask about an empty field, run `python -m tools.prefill <vault> <entity> <id>`. It shows what the vault already holds. Show each candidate and keep only what the person confirms.
- Material that fits no entity goes in the import report `unmapped`, quoted verbatim.
- Write `status: draft`. Only the person moves a record forward.

## Updating what exists

Look up the record by `type` and `id` before you write.

- No record: write the draft.
- Same value: change nothing.
- Field empty in the existing record: fill it. The record goes back to `draft`.
- Different value: **never overwrite.** Leave the record alone. Add an item to the import report `conflicts` (`type`, `id`, `summary` naming the field, the existing value, the incoming value and the source id, `resolution: pending`).

`status` values are `draft`, `in-review`, `approved`, `live`, `deprecated`. `visibility` values are `public` (the default) and `internal`. Conflict `resolution` values are `pending`, `kept-existing`, `took-incoming`. Import reports go in `<vault>/context-tier-3/import-reports/`.

## Step 4: Present it for review

Show drafts by entity, core first. For each group, say in plain words what each record holds and which source it came from. No YAML. Then ask what to change.

- The person edits by talking. Apply each change. If they rewrite a value, set `origin: human` on that record.
- Set `approved` (or `in-review` if someone else must check) only when the person says so and names the records, or says "approve all of these" about a group you just showed. Silence and "ok thanks" are not approval. Same for sources.
- For each `pending` conflict the person picks. `kept-existing`: leave the record. `took-incoming`: apply it, set the record to `draft`, show it again. Update `resolution`.

## Step 5: Fill the gaps

Re-run `python -m tools.completeness <vault> --tier core`. Ask for the next missing entity, one question at a time, from the question bank. Offer to take more links first. Anything you cannot read from a source, ask.

## Before you say done

Run these and fix every error:

```
python -m tools.validate_vault <vault>
python -m tools.check_sources <vault>
python -m tools.completeness <vault> --tier core
```

`check_sources` errors when `origin: import` has no sources. It warns on `pending` conflicts and on sources nothing cites.

You are not done while any check errors or any conflict is `pending`. Report in four lines: records written, approved, left as draft, and conflicts still pending. Name any core entity that is still empty.

## Rules

- Write only inside the vault.
- Never publish, send or post anything.
- Never store secrets, API keys or passwords. Tell the person if they paste one.
- Ask before deleting or deprecating a record.
