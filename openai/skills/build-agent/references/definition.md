# Writing an agent definition

## Example

```
create_agent({
  name: "Rent reminders",
  direction: "outbound",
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

## Fields

**role**: one sentence saying who it is and who it calls for. A first name and the business name make it
sound like a person.

**goal**: one or two sentences saying what a good call achieves, so it knows when to finish.

**flow**: short steps in order, one question each. Put a branch where it applies: "If they already paid,
thank them and close". Accept a rough answer unless the goal truly needs a date.

**facts**: what it knows. For each, ask: does this differ between two people on the same list?

| | `source` | Where the value comes from |
|---|---|---|
| Company name, opening hours, payment options | `"agent"` | `company_name` or `set_agent_facts`; the same on every call |
| A person's name, amount, date, reference | `"call"` | each person's `variables` in `add_contacts`, or `create_run({facts})` |
| What the agent asks the caller for | `"collect"` | the call itself |

Mark `must: true` on anything the call can't happen without. A person missing one is not added to the
campaign.

**greeting**: optional, one short sentence. `{fact}` is filled in, and a sentence whose fact is missing is
dropped. Leave it out for a sensible default. Breeze adds the AI and recording notice to English
greetings. In other languages the agent is told to say it in its first reply, so include it in the greeting
yourself if the business can give you the wording.

**outcomes**: leave them out. Breeze works out how calls are scored. Pass them only if the person named
specific ones (see **understand-results**).

**languages**: UK and US agents start in English, and Indian agents in English, Hindi, Tamil, Telugu,
Kannada and Malayalam. `get_agent_languages` lists what this workspace can use.

**voice**: match it to the agent's name. If `create_agent` returns a `voice_hint`, fix the voice with
`set_agent_voice` or choose another name.

## Writing a full prompt

For an agent built without a template, change `role`, `goal` or `steps` with `update_agent` instead. Use
`update_agent({campaign_id, custom_system_prompt})` only when those aren't enough: it replaces the whole
prompt, so read the current one first. Keep the same discipline: no per-person values, one question per step, a clear goal and a clear end.
Breeze's own rules are still added after it. Changing the prompt makes Breeze check the call type and
outcomes again.
