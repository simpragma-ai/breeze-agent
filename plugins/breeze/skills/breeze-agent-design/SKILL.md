---
name: breeze-agent-design
description: Use when building or changing a Breeze agent — turning someone's description into create_agent (role, goal, flow, facts, greeting, outcomes), drafting one from a single sentence with draft_agent, building an agent that ANSWERS calls (inbound), choosing create_agent_from_template instead, editing an agent with update_agent / set_agent_facts / set_agent_languages, or fixing an agent that sounds robotic, asks two things at once, says the wrong thing to the wrong person, promises a transfer, or hangs up in the wrong place. Not for outcome codes in depth (breeze-outcomes), test calls (breeze-testing) or campaigns (breeze-campaigns).
---

# Designing a Breeze agent

The agent speaks down a phone line to a real person who cannot re-read anything and will hang
up if it sounds like a form. Your job is to turn what the business owner told you into a short,
clear definition. Breeze turns that into the full prompt and adds its own rules.

## What Breeze already does — don't write it yourself

Every agent gets Breeze's shared call rules on every call, whatever its own text says:

- It says it is an **AI assistant** and that the **call is recorded** (added to the greeting if
  yours doesn't say it), and answers truthfully if asked.
- **Right person first:** no personal or account detail until the named person confirms; nothing
  at all to anyone else.
- **Short replies, one question per turn**, acknowledge before asking, numbers and dates spoken
  naturally, no symbols.
- **It cannot transfer a call** and never says it will; it offers a callback instead.
- **Stop / don't call me:** it ends politely at once, and the number goes on the workspace's
  do-not-call list.
- **People in a difficult situation** (money trouble, illness, bereavement, disability, caring,
  confused, distressed, a child): it stops the task, takes no sale or promise, offers a callback
  from a person; the call is marked `needs_care`.
- **Hang-up, hold, "can you hear me?"** and unclear speech are handled.
- **Sales calls** offer an opt-out; **debt collection** gets its own script rules (no threats or
  false consequences, agree what the person can manage, disputes noted not argued, and the
  debt-collector disclosure when collecting for another company).
- **The call type** (sales, service or debt collection) is worked out by Breeze from the agent
  itself — never ask the person for it, and there is no parameter for it. It decides the
  calling hours and which of these rules apply. `get_agent` shows it.

So your definition is about **this business and this call**, not safety boilerplate. If you put
"never transfer" or "say you are an AI" in the flow, it does no harm, but it adds nothing.

## Start from one sentence: draft_agent

When all you have is a short brief ("answer calls for my plumbing firm and take messages", "call
tenants a week before rent is due"), don't write the structure yourself: call
`draft_agent({description})`. It returns a complete draft (role, goal, steps, facts with
must-haves, greeting, outcomes) and **saves nothing**.

1. If the description doesn't say whether the agent **answers calls** or **places them**, the
   result is `{question, options}` instead of a draft. Ask the person that question, then call
   `draft_agent` again with `direction: "inbound"` or `"outbound"`. Never guess the direction.
2. Show the draft in plain words, let the person change it, then call `create_agent` with the
   draft's fields and its `direction`.
3. If you already have role, goal and steps, skip the draft and go straight to `create_agent`.

It is limited to 10 drafts an hour per workspace.

## Inbound agents: the ones that answer a number

Pass `direction: "inbound"` to `create_agent` for an agent that **answers** calls people make to a
Breeze number (reception, a bookings line, a support line). It gets a prompt for answering and
taking messages, a greeting that thanks the caller ("Hello, thanks for calling …"), and it is
never a sales call. Things that differ from an outbound agent:

- **No list.** The caller isn't known before the call, so don't make the caller's name a `call`
  fact. What you ask the caller (name, number, reason) is a `collect` fact; facts about the
  business (hours, address, services) are `agent` facts, set with `set_agent_facts`.
- **Write the flow as what a caller needs:** find out why they called, answer from the facts, take
  a message when you can't, say what happens next. Never promise a booking, quote or time you
  weren't given, and never say it can transfer the call.
- **Recognising callers (optional).** By default an inbound agent knows only the caller's number. To
  give it facts about the caller (their name, their account), point it at your own endpoint with
  `set_inbound_caller_lookup` (check it with `test_inbound_caller_lookup`; see what is set with
  `get_inbound_caller_lookup`). No answer in time means an unknown caller and the call goes ahead.
- **It only answers once a number rings it.** Connect one in `breeze-phone-numbers`
  (`connect_phone_number`); test it first by ringing it with `ring_my_agent`, or have it ring you with `test_call_me`.

## create_agent — the normal path

Use it for anything specific (most things). `create_agent_from_template` only when
`list_templates` has a template that genuinely matches — read it with `get_template` first.

```
create_agent({
  name: "Rent reminders",
  role: "Sam, calling for Oakfield Lettings, a letting agent in Leeds",
  goal: "Remind the tenant their rent is due, find out when they will pay, and note any problem they mention.",
  flow: [
    "Say the rent amount and the date it is due",
    "Ask when they expect to pay",
    "If they mention a problem with the property, ask briefly what it is",
    "Confirm what was agreed once, then say goodbye"
  ],
  facts: [
    {name: "company_name", source: "agent", must: true},
    {name: "tenant_name", source: "call", must: true, description: "Tenant's name", example: "James Whitfield"},
    {name: "rent_amount", source: "call", must: true, description: "Rent due", example: "£950"},
    {name: "due_date", source: "call", must: true, description: "Date the rent is due", example: "1 November"}
  ],
  greeting: "Hello, this is Sam calling from {company_name}. Am I speaking with {tenant_name}?",
  company_name: "Oakfield Lettings"
})
```

### role — one sentence
Who it is and who it calls for. A first name and the business make it sound like a person.

### goal — what a good call achieves
One or two sentences. Say what counts as done, so it knows when to close.

### flow — the steps, one ask each
- Short imperative steps, in order; Breeze numbers them and enforces one ask per turn.
- Put the branch inline where it applies ("If they already paid, thank them and close").
- No identity-check step (Breeze does that), no transfer step, no "say you are an AI" step.
- Take a rough answer: "next week" is enough unless the goal truly needs a date.

### facts — what it knows
Decide each by one question: **does it differ between two people in the same campaign?**

| | source | where the value comes from |
|---|---|---|
| Company name, agent name, opening hours, payment options | `"agent"` | `company_name` / `set_agent_facts` — same on every call |
| The person's name, amount, date, reference | `"call"` | each contact's `variables` in `add_contacts`, or once for a whole run with `create_run({facts})` |

Mark `must: true` on anything the call cannot happen without. A person missing a must-have is
not called and is listed back to you. Never write a per-person value into role, goal or flow —
those are spoken to everyone.

### greeting — optional
One short sentence with `{fact}` placeholders. A sentence whose fact is missing is dropped, so a
blank name never produces "…am I speaking with?". Omit it for a sensible default.

An agent made from a template can have its own opening line too: pass `greeting` to
`create_agent_from_template` or `update_agent` (up to 300 characters, in the agent's main language). Breeze
always adds that it is an AI and that the call is recorded.

### outcomes — leave them out
Breeze works out how calls are scored from the role, goal and steps, and adds the standard
outcomes every call can end in. Pass `outcomes` only if the person named specific ones. To see or
change them afterwards: `get_agent`, `update_agent({outcomes})` — see **breeze-outcomes**.

### languages
UK and US workspaces default to English; India to all six (en, hi, ta, te, kn, ml). One agent
switches when the person asks. Change with `set_agent_languages`; check with
`get_agent_languages`.

### voice — match it to the name
UK and US agents can speak with a **female** (the default) or **male** voice. Choose it when you
create the agent (`voice: "male"`) or later with `set_agent_voice`; `get_agent_voice` shows the
current one and the options. **Pick the voice that matches the agent's name**: an agent called James
with the default female voice sounds wrong on the first call. Breeze checks: if the name clearly
belongs to the other gender, `create_agent` returns a `voice_hint` and `get_agent_voice` a `hint` —
fix it with `set_agent_voice`, or choose a different name. India agents use the standard Indian voice
for now; asking for `male` there is refused.

## After creating it

1. `get_agent` — tell the person in two or three lines what it will say, what it needs per
   person, and its call type.
2. `get_agent_facts` — anything in `missing_on_agent` must be set with `set_agent_facts` before
   contacts can be added.
3. A test call — **breeze-testing**. Before the first launch Breeze also runs an automatic
   **go-live check**; `launch_run` returns `REVIEW_BLOCKED` with the issues if something must
   change (for example a sales agent written as service, or a prompt that asks for card numbers).

## Changing an agent

| Change | Tool |
|---|---|
| Name, or its whole prompt | `update_agent({campaign_id, name?, custom_system_prompt?})` — `null` prompt goes back to the template's script |
| How calls are scored | `update_agent({campaign_id, outcomes})` — a list, `"derive"` or `"accept_suggestion"` (**breeze-outcomes**) |
| Company name, opening hours, other agent facts; must-have on/off | `set_agent_facts` |
| Languages | `set_agent_languages` |
| Voice (female or male; UK and US) | `set_agent_voice` |

A changed prompt re-checks the call type, works the outcomes out again (keeping codes whose meaning
still holds) and re-runs the go-live check before the next launch.
When you write a full `custom_system_prompt`, keep the same discipline: no per-person values in
it (they arrive in a silent "[Context — …]" note on each turn), one ask per step, a clear goal
and a clear close. Breeze's shared rules are still added after it and win if they conflict.

## Fixing what you hear on a test call

| Symptom | Usual fix |
|---|---|
| Says the wrong name / amount | the fact is wrong or missing on the contact — fix the data, not the prompt |
| Two questions at once, long replies | split the flow step |
| Argues or repeats after a no | add the branch to the step: "If they say no, thank them and close" |
| Doesn't know when to finish | sharpen the goal and make the last step "confirm once, then say goodbye" |
| Says something it can't know (prices, availability, offers) | add a step or branch: "If asked about X, say a colleague will follow up" |
| Wrong register ("awesome", "reach out") on a UK call | say the register in the role: "warm, plain British English" |

Change one thing, call again, compare.
