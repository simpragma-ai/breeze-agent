# Breeze for your AI assistant

Build, test and run [Breeze](https://studio.simpragma.com) AI phone agents from the assistant you
already use — Claude, Claude Code, ChatGPT, Codex, Cursor, Copilot or Gemini CLI.

| | What it is | What it gives you |
|---|---|---|
| **The Breeze connection** (MCP server) | `https://studio.simpragma.com/mcp/claude`, hosted by Breeze | Tools that *do* things: build an agent, call your own phone, load a list, pause a campaign, read results and spend |
| **The Breeze plugin** (skills) | `plugins/breeze/skills/` | Know-how that makes your assistant do them *well*: designing an agent, choosing outcomes, what to test, the calling rules |

The connection lets an assistant act; the skills stop it from building a technically valid agent
that sounds like a form, scores the wrong outcomes, or gets launched without the person's own yes.

## What the connection can do

In plain words, the connection can: **build and change** agents, campaigns, contact lists and
workspace settings — who would be called, which number answers, how inbound calls are routed;
**ring your own verified phone** so you can hear an agent; **pause** a campaign that is running;
**buy a phone number**, charged to your prepaid credit, never without your yes to its price; and
**read** everything the workspace has — campaigns, call results, transcripts and spend.

**What it cannot do.** It cannot start calls to a contact list: there is no launch tool on this
connection, so an assistant can build a campaign and stage its list, and then a person launches it
in Breeze Studio. It cannot resume a paused campaign, ask Breeze to take the workspace live, or
let anybody into the workspace — all of those are a person's steps in Studio. **It cannot delete
anything**: no tool removes an agent, a campaign, a run, a contact, a call record or a recording,
though the tools that set a value replace what was there, and one of them can clear it. It sends
nothing outward — no email, no message, no post — and it shares data with nobody.

**The people being called are told too.** Before anything else, every Breeze call — inbound or
outbound, in every country — tells the person they are speaking to an AI assistant and that the
call is recorded. The sentence is added by the platform after the business's own script, so no
agent, and no assistant, can remove it. It is a specific spoken line, not implied by "an AI is
calling".

**New here? Read [docs/getting-started.md](docs/getting-started.md).**

## Install

**Claude Code** — the connection and the skills in one plugin:

```
/plugin marketplace add simpragma-ai/breeze-agent
/plugin install breeze@simpragma
```

Restart Claude Code when asked, run `/mcp`, pick **breeze** → **Authenticate**. A browser opens:
sign in — or create your Breeze account right there — answer two questions about your business,
choose what the assistant may do, and click **Allow**. No keys to copy.

(Connection only, without the skills: `claude mcp add --transport http breeze https://studio.simpragma.com/mcp/claude`.)

**Other assistants** get the connection; the setup for each is in
[docs/getting-started.md](docs/getting-started.md#1-connect-your-assistant). Skills are a Claude
feature, so elsewhere the files in [`plugins/breeze/skills/`](plugins/breeze/skills/) are plain
markdown you can read or paste in — they are written to make sense to a person too.

Workspace admins see and disconnect connected assistants in Breeze Studio → **API keys** →
*Connected apps*.

### Scripts and CI: API keys

Where no browser can open, your workspace's own scripts can use a scoped API key (Studio →
**API keys**) as a Bearer token. This is the workspace acting on itself rather than an assistant
acting for you, so it uses Breeze's full address, `/mcp`, which does include launching — the same
tools a person has in Studio, and the same server-side rules:

```json
{ "mcpServers": { "breeze": { "type": "http", "url": "https://studio.simpragma.com/mcp",
  "headers": { "Authorization": "Bearer ${BREEZE_API_KEY}" } } } }
```

## Skills

| Skill | Use it for |
|---|---|
| `breeze-getting-started` | the first run: check credit, verify your phone, build an agent, hear it, first small campaign |
| `breeze-agent-design` | turning a description into a good agent; changing one |
| `breeze-outcomes` | the outcome codes an agent reports, and reading results |
| `breeze-testing` | test calls to your own phone, and what to try before going live |
| `breeze-campaigns` | lists, campaigns, days and hours, progress, results, credit and spend |
| `breeze-compliance` | calling hours and holidays, call types, launching, refusals |
| `breeze-phone-numbers` | your own number for calling customers, and inbound calls |

## Permissions: start narrow

| On the sign-in screen | Scope | Lets the assistant |
|---|---|---|
| **View** | `read` | see agents, campaigns, results, transcripts and spend — always on |
| **Build** | `write` | create and change agents, campaigns and lists |
| **Call my phone** | `dial` | ring your own verified phone to hear an agent, pause a running campaign, buy a number |

Each one is a tick box you can clear before you approve, except **View**, which every connection
needs. Nothing on this connection reaches a customer: campaigns are launched by a person in Breeze
Studio, and a phone number is never bought without your yes to its price.

## The rules are on the server, not in the tools

Everything that matters is enforced by Breeze itself, however the request arrives — an
assistant, a script, a CRM or a person in Studio:

- **Calling hours and public holidays** by country and call type (sales, service, debt
  collection). Breeze works out the call type itself; there is no override.
- **Domestic calls only**, from the business's own number.
- **At most 7 calls to one person in 7 days** (debt collection: once a day).
- **Opt-outs** — "don't call me again" or STOP to a text — honoured for good.
- **AI and recording notices** — the disclosure line described above — right-person checks and
  care for people in a difficult situation, on every call.
- **A go-live check** on every agent before its first campaign.
- **Test mode** for new workspaces: only your own verified phones and test numbers.
- **Prepaid credit**: no credit, no calls.
- **Launching is a person's step, and it is two steps even then.** Before a run starts, whoever
  launches it is shown who will be called, when and what it will cost, and must accept an
  **attestation**: that they have a lawful basis to call everyone, screened the list against the
  do-not-call registers that apply (US National DNC, UK TPS/CTPS, India NCPR — Breeze doesn't
  check these), and removed opt-outs. Their acceptance is recorded. This connection has no launch
  tool at all, so an assistant can neither launch a run nor accept the attestation.

An assistant cannot talk its way past any of these, because none of them live in the tools.

## Layout

```
.claude-plugin/marketplace.json    the marketplace
plugins/breeze/
  .claude-plugin/plugin.json
  .mcp.json                        the Breeze connection
  skills/                          the seven skills above
docs/getting-started.md            the guide for business users
```

## Support

Your Simpragma contact.

## Licence

MIT — see [LICENSE](LICENSE). The plugin and skills are free to use and adapt; using Breeze
itself needs a Breeze account and is covered by its own terms.
