# Example vault: HockeyStack (core tier only)

This is a worked example and a CI fixture. It is not company data for this project.

- **Unofficial.** Built by an agent from the company's own public web pages on 2026-12-02. Not
  affiliated with, reviewed by, or endorsed by the company.
- **One-folder exception.** The rest of this repo holds structure only. Real company records
  normally live in a separate private vault. This folder is the single exception.
- **Core tier only.** One company, five offerings, one ICP, three personas, five source records.
- **Everything is `draft`.** Run derive with `--include-drafts`.
- **Paraphrased.** No page copy beyond one eight-word headline. Nothing is quoted from customers.
  No customer or person is named.
- **One input is not from the site.** The ICP's industry and company types were supplied by the
  maintainer. The company's pages don't state them. The ICP record says so.
- **Inferred fields are flagged.** Where the company does not say it (ICP disqualifiers, persona
  seniority and priorities, offering availability), the record's `notes` says the value is inferred.
  Treat those values as a starting point for a human to confirm.
- **Contradictions are kept.** Where two pages disagree, the company record's `notes` lists both.

## Run it

```
python -m tools.validate_vault examples/hockeystack
python -m tools.completeness examples/hockeystack --tier core --strict
python -m tools.check_sources examples/hockeystack
python -m tools.derive examples/hockeystack <tool> --include-drafts --format text
```
