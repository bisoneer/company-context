---
tool: Notion AI
vendor_url: https://www.notion.com
category: workspace
retrieved: 2026-12-02
status: partial
sources:
  - url: https://www.notion.com/help/instructions-for-notion-agent
    type: help-center
    retrieved: 2026-12-02
  - url: https://www.notion.com/help/view-your-notion-agent-memories
    type: help-center
    retrieved: 2026-12-02
  - url: https://www.notion.com/help/custom-agents
    type: help-center
    retrieved: 2026-12-02
  - url: https://www.notion.com/help/best-practices-for-creating-and-optimizing-a-custom-agent
    type: help-center
    retrieved: 2026-12-02
---

# Notion AI

Notion has no company-context record. Its context lives in ordinary pages and a memory database, and comes in three layers. Instructions are one personal page of default behavior. Memories are agent-written facts about the user. Custom Agents each carry their own instructions page plus scoped access to pages, databases and tools.

Admin-UI screens and exports were not provided for Notion. This note is public docs only.

## How context gets in

- Instructions page: Settings > Notion AI > Add Instructions. Create from scratch, from a template, or from an existing page via the page menu. One page is active at a time. A personal setting, not shared by default.
- Memories: written by the agent during chats. Saved in a Memories database, with an About page summarizing the user. Editable and deletable. Private per user. Not built from other pages or connected apps.
- Memories over MCP: an external agent connected through the Notion MCP can read and write the same Memories using Notion's memory tools.
- Custom Agent instructions: an instructions page inside each agent. The agent updates it as the user chats, and it can be hand-edited. Created by chat, template or blank.
- Custom Agent access: pages, databases and tools granted one by one. View access is the usual choice.
- Workspace switch: workspace owners can turn Memories off for everyone. Custom Agents have a separate memory toggle, off by default.

Translation: Notion models three scopes that the other tools here blur together. Always-on personal rules, learned per-user facts, and per-agent task instructions. Company facts are left to whatever pages the agent is pointed at.

## Inputs

| Field | Where | Type | Required | Limit | Source | Notes |
|---|---|---|---|---|---|---|
| Instructions page | Settings > Notion AI | page reference | no | one active | help-center | Tone, formatting, output structure, role or team context |
| Instructions content | Instructions page | free text | no | none stated | help-center | Docs advise short, specific, positive phrasing |
| Memories | Memories database | records | no | none stated | help-center | Role, team, collaborators, projects, frequent pages, corrections |
| Memories about page | Memory settings | generated summary | no | none stated | help-center | Read by agents |
| Use memories | Memory settings | toggle | no | on by default | help-center | Also stops MCP tools using them |
| Workspace memories switch | Workspace settings | toggle | no | owner only | help-center | Applies to Notion Agent and MCP-connected tools |
| Custom Agent instructions | Custom Agent settings | free text page | yes | none stated | help-center | Outcome, examples, destination, boundaries, edge cases |
| Custom Agent triggers and schedule | Custom Agent settings | enum plus schedule | no | none stated | help-center | Operational |
| Custom Agent tools and access | Custom Agent settings | list of grants | no | per item | help-center | Operational, scopes what the agent reads |
| Custom Agent model | Custom Agent settings | enum | no | none stated | help-center | Operational |
| Custom Agent memories | Custom Agent settings | toggle | no | off by default | help-center | |

## Not found

- Size limit on the Instructions page or Custom Agent instructions.
- Any shared, workspace-level company description, ICP, persona or competitor record.
- Field schema inside Memories records.
- Admin-UI screens for these settings.
- Whether Instructions can be set through the API. Only MCP memory tools are documented.
