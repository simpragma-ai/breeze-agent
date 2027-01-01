# Breeze for your AI assistant

Build and test [Breeze](https://studio.simpragma.com) AI phone agents, and read their results, from the
assistant you already use.

| Your assistant | Start here |
|---|---|
| **Claude**, Claude Desktop and Claude Code | [claude/](claude/README.md) |
| **ChatGPT** | [openai/](openai/README.md) |
| **Other assistants**, including Cursor, Codex, Copilot and Gemini CLI | [docs/getting-started.md](docs/getting-started.md) |

Each page describes only its own connection, because the tools differ. For example, Claude can prepare a
campaign but a person launches it in Breeze Studio.

## Claude Code in two lines

```
/plugin marketplace add simpragma-ai/breeze-agent
/plugin install breeze@simpragma
```

## Scripts and CI: API keys

Your workspace's own scripts can use a scoped API key (Breeze Studio → **API keys**) as a Bearer token. They
use Breeze's full address, `/mcp`, which includes launching campaigns, so give a key only the permissions it
needs:

```json
{ "mcpServers": { "breeze": { "type": "http", "url": "https://studio.simpragma.com/mcp",
  "headers": { "Authorization": "Bearer ${BREEZE_API_KEY}" } } } }
```

## Layout

```
.claude-plugin/marketplace.json   the Claude marketplace
claude/                           the Claude plugin: its README, connection and skills
openai/                           the ChatGPT plugin: its README, connection and skills
scripts/                          checks for both plugins, and the ChatGPT ZIP build
docs/getting-started.md           setup for other assistants
```

## Licence

MIT, see [LICENSE](LICENSE). Using Breeze itself needs a Breeze account and is covered by its own terms.
