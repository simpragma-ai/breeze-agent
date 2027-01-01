# Breeze in ChatGPT

Build, test and review [Breeze](https://studio.simpragma.com) AI phone agents by talking to ChatGPT.
An agent can answer your business line, or call your customers for reminders, follow-ups and
confirmations.

This page covers the **Breeze AI Voice Agent** plugin for ChatGPT only. Using another assistant? See
[getting started](https://github.com/simpragma-ai/breeze-agent/blob/main/docs/getting-started.md).

## What ChatGPT can do

- **Build and change agents:** wording, facts, languages, voice and call outcomes.
- **Ring your own phone** so you can hear an agent. You verify the phone first with a code.
- **Prepare a campaign:** create it, check your list and load the people to call.
- **Pause** a campaign that is running.
- **Read** agents, campaigns, call results, transcripts, your team list and remaining call credit.

## What ChatGPT cannot do

There is no tool in this plugin for any of these. A person does them in Breeze Studio:

- start calls to a contact list, or resume a paused campaign
- accept the lawful-calling statement shown before a launch
- ask Breeze to take your workspace live
- let someone into your workspace
- buy, rent or connect a phone number
- add credit, or see spending and statements
- remove a number from your do-not-call list

## What ChatGPT can replace or remove

No tool deletes an agent, a campaign, a call record, a transcript or a recording. Some tools do
replace what was there:

- **Loading a list** adds people by default. If you ask ChatGPT to replace the list, the people already
  on that campaign are removed first. This works only before the campaign has started.
- **Changing an agent** overwrites the setting you change, such as its prompt or outcomes.

## Where your data goes

- ChatGPT receives what the tools return. That includes call transcripts, contact details and your
  team's names and emails when you ask for them.
- Breeze stores your agents, lists, call recordings, transcripts and results in your workspace. See
  the [privacy policy](https://breeze.simpragma.com/privacy).
- If you set up **caller lookup**, Breeze sends each caller's phone number to the web address you
  choose, so your system can say who is calling. It is off unless you set it up.

## Connect

Find **Breeze AI Voice Agent** in ChatGPT's plugin directory, add it and connect. Sign in or create
your Breeze account, then choose what ChatGPT may do:

| Permission | Lets ChatGPT |
|---|---|
| **View** | see agents, campaigns, results and transcripts. Every connection needs this one |
| **Build** | create and change agents, campaigns and contact lists |
| **Call my phone** | ring your own verified phone, and pause a running campaign |

## Try it

1. *"Verify my phone number +44 7…"* Breeze rings you and reads out a code. Tell ChatGPT the code.
2. *"Build me an agent that reminds customers about tomorrow's appointment."*
3. *"Give me a test call."* Talk to it as a customer would, then ask for changes.
4. *"Prepare a campaign for these people."* ChatGPT gives you a link, and you launch it in Studio.
5. *"How did it go? Show me the transcripts."*

A new workspace is in **test mode**: its agents reach only your own verified phones and test numbers.
Ask *"what's left before I can go live?"* when you are ready.

## What the people being called hear

- **They are told it is an AI assistant, and about recording.** Breeze adds this to every agent, and
  no tool can switch it off. In English it is part of the opening line. In other languages the agent
  is instructed to say it in its first reply, if the opening line hasn't.
- **They can ask not to be called again.** Their number goes on your workspace's do-not-call list,
  which Breeze checks before every campaign call. Only a person signed in to Studio can take a number off.
- **Campaign calls keep to the calling hours** for the person's country and the type of call. See the
  [calling rules](https://breeze.simpragma.com/docs/calling-rules).

**Do-not-call registers are your responsibility.** Breeze does not check national registers such as
the US National DNC, UK TPS/CTPS or India NCPR. Load only people you may lawfully call.

## Skills

| Skill | Use it to |
|---|---|
| `get-started` | go from a new account to hearing your first agent |
| `build-agent` | turn a description into an agent, or change one |
| `test-agent` | try an agent on your own phone and decide if it is ready |
| `prepare-campaign` | load a list, plan the calls and hand over to Studio for launch |
| `understand-results` | read results and transcripts, and fix how calls are scored |

## Disconnect

Breeze Studio → **API keys** → *Connected apps* → **Disconnect**. This needs a workspace admin.

## Support

founders@simpragma.com
