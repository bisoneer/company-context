---
tool: Clay
vendor_url: https://www.clay.com
category: enrichment
retrieved: 2026-12-02
status: verified
sources:
  - url: https://university.clay.com/docs/knowledge-hub
    type: help-center
    retrieved: 2026-12-02
---

# Clay

Clay keeps business context in a Knowledge Hub, a tab in the main left nav (beta). It is a reviewable record that Clay drafts from the company website, workspace activity, chats and uploaded documents. Admins accept or dismiss each proposed change. The global agent, Claygent prompts and Sequencer campaigns all read it. The older "AI context" settings page is replaced by it.

Admin-UI screens and exports were not provided for Clay. This note is public docs only.

## How context gets in

- Auto-created from the workspace's company domain. No setup step. If no domain is available, a start screen takes a company website, a file or a connected app.
- Documents in the Context panel: file upload, or Notion, Google Drive and GitHub connections. Read-only sync. A manual refresh pulls recent edits. Uploading a file with the same name replaces it.
- Chat with the global agent: the agent asks questions and proposes edits. Nothing applies until accepted.
- Suggestions queue: Clay proposes changes from workspace activity and documents. One suggestion can touch several sections. Admin accepts or dismisses each one.
- Direct edit: Edit, Add subsection, Add section, Delete (admin role).
- CLI: `clay knowledge-hub business-context` with `get`, `propose`, `suggestions list`, `suggestions get`, `suggestions accept`, `suggestions reject`. Propose needs a unique request ID. Accept names the revision that was reviewed.
- Reference in prompts: the `@` menu in the agent, Claygent and Sequencer prompts inserts a whole section, one subsection (a profile or persona) or an uploaded document, under "My business context".

Translation: Clay is the first tool here with a proposal and review workflow and optimistic revision checking on writes. A schema that wants to feed it should expect "propose, then accept" semantics, not direct overwrite.

## Inputs

| Field | Where | Type | Required | Limit | Source | Notes |
|---|---|---|---|---|---|---|
| Company Description | Knowledge Hub, fixed section | prose | no | none stated | help-center | One of five fixed sections |
| Ideal Customer Profile | Knowledge Hub, fixed section | prose plus subsections | no | 5 subsections | help-center | One profile per subsection |
| Buyer Personas | Knowledge Hub, fixed section | prose plus subsections | no | 5 subsections | help-center | One persona per subsection |
| Interest Signals | Knowledge Hub, fixed section | prose | no | none stated | help-center | Which signals matter |
| End Market | Knowledge Hub, fixed section | prose | no | none stated | help-center | |
| Custom section | Knowledge Hub | title plus prose | no | 3 sections | help-center | Referenceable by `@` like fixed ones. Delete cannot be undone |
| Company website | Start screen | url | no | none stated | help-center | Only shown when no workspace domain exists |
| Context documents | Context panel | files and app documents | no | 20 total | help-center | Upload plus connected-app documents count together |
| Uploaded file, text types | Context panel | Markdown, text, CSV | no | 1,000,000 characters | help-center | |
| Uploaded file, office types | Context panel | PDF, PowerPoint, Word | no | 10 MB | help-center | |
| Notion pages | Context panel | page selection | no | none stated | help-center | Pages shared with Clay. Databases excluded |
| Google Drive files | Context panel | Docs, Slides, PDF, PowerPoint, Word, text, Markdown, CSV | no | 10 MB each | help-center | |
| GitHub files | Context panel | Markdown and text | no | under 1 MB each | help-center | From repositories the connected account can access |
| Suggestion | Review suggestions | proposed change | n/a | 5 pending | help-center | Agent will not propose a sixth until one is resolved. Admins only |
| Proposal payload | CLI `propose` | structured input via `--input` | yes | unique `--request-id` | help-center | Input format is in the CLI help. unverified |
| Review revision | CLI `accept` | version ID | yes | n/a | help-center | Names the version the reviewer saw |
| Reject reason | CLI `reject` | text | no | none stated | help-center | |

## Not found

- Character limits on section and subsection bodies.
- The schema of the CLI `propose` input.
- Subsection fields. They appear to be free prose, not typed fields.
- Admin-UI screens for this feature.
- A non-CLI API or MCP write path for Knowledge Hub. A Clay MCP exists but its context tools were not checked.
- Whether a workspace holds more than one Knowledge Hub.
