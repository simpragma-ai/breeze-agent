# Breeze in Claude

Build, test and review [Breeze](https://studio.simpragma.com) AI phone agents by talking to Claude.
An agent can answer your business line, or call your customers for reminders, follow-ups and
confirmations.

This page covers the Breeze connection for Claude only:
`https://studio.simpragma.com/mcp/claude`. Using another assistant? See
[getting started](../docs/getting-started.md).

## What Claude can do

- **Build and change agents:** wording, facts, languages, voice and call outcomes.
- **Ring your own phone** so you can hear an agent. You verify the phone first with a code.
- **Prepare a campaign:** create it, check your list and load the people to call.
- **Pause** a campaign that is running.
- **Buy a phone number** with your prepaid credit. Breeze returns a quote first, and Claude is told to
  buy only after you say yes to it.
- **Read** agents, campaigns, call results, transcripts, your team list, balance and spend.

## What Claude cannot do

There is no tool on this connection for any of these, whatever you allow when you connect. A person
does them in Breeze Studio:

- start calls to a contact list, or resume a paused campaign
- accept the lawful-calling statement shown before a launch
- ask Breeze to take your workspace live
- let someone into your workspace
- add credit
- remove a number from your do-not-call list

## What Claude can replace or remove

No tool deletes an agent, a campaign, a call record, a transcript or a recording. Some tools do
replace what was there:

- **Loading a list** adds people by default. If you ask Claude to replace the list, the people already
  on that campaign are removed first. This works only before the campaign has started.
- **Changing an agent** overwrites the setting you change, such as its prompt or outcomes.
- **Connecting a number** to an agent replaces the agent that answered it before.

## Where your data goes

- Claude receives what the tools return. That includes call transcripts, contact details and your
  team's names and emails when you ask for them.
- Breeze stores your agents, lists, call recordings, transcripts and results in your workspace. See
  the [privacy policy](https://breeze.simpragma.com/privacy).
- If you set up **caller lookup**, Breeze sends each caller's phone number to the web address you
  choose, so your system can say who is calling. It is off unless you set it up.
- Breeze can email your workspace admins when credit runs low. You can change or stop that from Claude.

## Connect

**Claude Code**

```
/plugin marketplace add simpragma-ai/breeze-agent
/plugin install breeze@simpragma
```

Restart when asked, run `/mcp`, then choose **breeze** → **Authenticate**.

**Claude Desktop and claude.ai** (paid plans): **Customize** → **Plugins** → **Add** → **Add
marketplace** → **Add from a repository**, and enter `simpragma-ai/breeze-agent`. Then **Discover** →
**Breeze** → **Add**.

**Connection only, without the skills:** **Customize** → **Connectors** → **+ Add** → **Add custom
connector**, name it `Breeze` and use the address at the top of this page.

A browser opens. Sign in or create your Breeze account, then choose what Claude may do:

| Permission | Lets Claude |
|---|---|
| **View** | see agents, campaigns, results, transcripts and spend. Every connection needs this one |
| **Build** | create and change agents, campaigns and contact lists, and connect a number you own |
| **Call my phone** | ring your own verified phone, pause a running campaign, and buy a phone number |

## Try it

1. *"What's my Breeze balance?"*
2. *"Verify my phone number +44 7…"* Breeze rings you and reads out a code. Tell Claude the code.
3. *"Build me an agent that reminds tenants their rent is due and asks when they'll pay."*
4. *"Give me a test call."* Talk to it as a customer would, then ask for changes.
5. *"Prepare a campaign for these people."* Claude gives you a link, and you launch it in Studio.
6. *"How did it go? Show me the transcripts."*

A new workspace is in **test mode**: its agents reach only your own verified phones and test numbers.
Ask *"what's left before I can go live?"* when you are ready.

## What the people being called hear

- **They are told it is an AI assistant, and about recording.** Breeze adds this to every agent, and
  no tool can switch it off. In English it is part of the opening line. In other languages the agent
  is instructed to say it in its first reply, if the opening line hasn't.
- **They can ask not to be called again.** Their number goes on your workspace's do-not-call list,
  which Breeze checks before every campaign call. Only a person signed in to Studio can take a number off.
- **Campaign calls keep to the calling hours** for the person's country and the type of call. Sales
  and debt-collection calls are not made on public holidays. See the
  [calling rules](https://breeze.simpragma.com/docs/calling-rules).

**Do-not-call registers are your responsibility.** Breeze does not check national registers such as
the US National DNC, UK TPS/CTPS or India NCPR. Load only people you may lawfully call.

## Skills

The plugin includes skills that teach Claude to use the connection well:

| Skill | Use it to |
|---|---|
| `get-started` | go from a new account to hearing your first agent |
| `build-agent` | turn a description into an agent, or change one |
| `test-agent` | try an agent on your own phone and decide if it is ready |
| `prepare-campaign` | load a list, plan the calls and hand over to Studio for launch |
| `understand-results` | read results, transcripts and spend, and fix how calls are scored |
| `get-phone-number` | buy or connect a number |

## Disconnect

Breeze Studio → **API keys** → *Connected apps* → **Disconnect**. This needs a workspace admin.

## Support

founders@simpragma.com
