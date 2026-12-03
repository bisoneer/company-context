# Example vault: Thinking Machines Lab (core tier only)

This is a worked example and a CI fixture. It is not company data for this project.

- **Unofficial.** Built by an agent from the company's own public web pages on 2026-12-02. Not
  affiliated with, reviewed by, or endorsed by the company.
- **One-folder exception.** The rest of this repo holds structure only. Real company records
  normally live in a separate private vault. This folder is the single exception, with the
  HockeyStack example.
- **Core tier only.** One company, two offerings, one ICP, two personas, nine source records.
- **Everything is `draft`.** Run derive with `--include-drafts`.
- **Paraphrased.** No page copy beyond short names and titles. Nothing is quoted from customers.
  No person is named. Two universities are named in one persona note, as the company's own page
  shows them.
- **The ICP and both personas are inferred.** Nobody supplied them and the company's pages state no
  target buyer or job titles. Each record's `notes` says which parts are inferred. A human should
  confirm or replace them.
- **Gaps are kept.** The personas have no `titles`, and the academic persona has no `seniority`,
  because no page states them. No headquarters record exists because no page names a headquarters.
  The founding year comes from Wikidata. No company page states it.
- **Not collected.** Pricing, funding and valuation. The Inkling license terms.
- **What derive finds.** Profound's persona name field has a 50 character limit and derive measures
  the two persona names joined together. HockeyStack and ZoomInfo ask for ICP firmographics the
  pages don't give.

## Run it

```
python -m tools.validate_vault examples/thinking-machines
python -m tools.completeness examples/thinking-machines --tier core
python -m tools.check_sources examples/thinking-machines
python -m tools.derive examples/thinking-machines <tool> --include-drafts --format text
```
