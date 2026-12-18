# ChatGPT / Codex plugin package (tracked source)

This folder is the source of truth for the plugin submitted at
`platform.openai.com/plugins` (org `simpragma`, project `Breeze Prod`). Nothing here is
ChatGPT-specific wording left over from Claude — this exists because OpenAI's submission format
(the [agent-plugins.org](https://agent-plugins.org) schema) is a different package shape than the
Claude Code plugin in `plugins/breeze/`, not a copy of it.

Previously this lived only as a ZIP in a scratch folder, hand-built and never committed — the
submission and this repo had no connection to each other. This folder replaces that.

## Files

- `plugin.json` — the Agent Plugins manifest; OpenAI-specific listing copy, review and
  publication metadata live under `extensions.com.openai`.
- `mcp.json` / `.mcp.json` — the MCP server entry (`https://studio.simpragma.com/mcp/chatgpt`,
  the tool-filtered profile — not the same URL used for Claude's submission). OAuth URLs are the
  real, live endpoints (confirmed against `https://studio.simpragma.com/.well-known/oauth-authorization-server`),
  not guessed.
- `.codex-plugin/plugin.json` — only read by OpenAI if `plugin.json`'s `extensions.com.openai` is
  absent, which it isn't here, so this is purely for someone installing the package directly as a
  Codex plugin outside the ChatGPT submission. Kept in sync by hand when `plugin.json` changes.
- `assets/logo.png` — the icon currently live in the ChatGPT listing (a white "B" + soundwave mark,
  not Breeze's newer "Comet Trail" mark from `breeze-plan/docs/marketing/brand/breeze-logo/`).
  Swapping it is an open brand decision, not done here — see
  `breeze-plan/docs/marketing/specs/chatgpt-app-directory-spec.md`.

## Rebuilding the ZIP

```
./scripts/build-chatgpt-plugin.sh
```

Writes `dist/breeze-ai-voice-agent.zip` (gitignored). Run this after any change to this folder,
then upload the result at platform.openai.com/plugins → the existing plugin → Upload plugin.

## What's deliberately not here yet

- **Skills.** The original hand-built bundle included a `skills/` folder copied verbatim from the
  Claude Code plugin (`plugins/breeze/skills/`) — its descriptions are written for Claude's
  skill-loading logic ("Use when..."), not for a human browsing ChatGPT's app directory. Rather
  than ship that known-bad copy in the first real public submission, skills are omitted here.
  Adding them back means writing ChatGPT-facing summaries separately, not reusing the Claude
  frontmatter.
- **Review test cases, reviewer credentials, demo recording.** `extensions.com.openai.review` only
  has the commerce declaration so far. The 5 positive / 3 negative test cases are drafted in
  `chatgpt-app-directory-spec.md` §6 but not yet in this manifest; reviewer credentials go in the
  dashboard directly, never in this file or in git (see the directory-submission-runbook in
  `breeze-plan`).
