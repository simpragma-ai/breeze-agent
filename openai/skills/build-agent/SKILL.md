---
name: build-agent
description: Use when creating a Breeze voice agent from a description, or changing one. Covers its role, steps, facts, greeting, languages, voice and how it recognises callers, and fixing an agent that sounds robotic, asks two things at once or says something wrong. Not for placing test calls (test-agent) or changing how calls are scored (understand-results).
---

# Build or change a Breeze agent

Turn what the business told you into a short, clear definition. The agent speaks to a person who can't
re-read anything, so short beats complete.

## Create one

1. **Settle the direction.** An agent either answers calls (`inbound`) or places them (`outbound`). If
   the description doesn't say, ask. Never guess.
2. **Draft it.** From a short brief, call `draft_agent({description, direction?})`. It saves nothing. If
   it returns a question, ask the person and call it again with their answer.
   Use a template only when one really fits: `list_templates`, then `get_template`, then
   `create_agent_from_template`.
3. **Show the draft** in plain words and let the person change it.
4. **Create it** with `create_agent`. [references/definition.md](references/definition.md) explains each
   field and has a full example. Read it before writing a definition yourself.
5. **Check it.** `get_agent` shows what was saved and the call type. `get_agent_facts` lists anything in
   `missing_on_agent`; set those with `set_agent_facts`.
6. **Report back** in two or three lines: what it will say, what it needs for each person, and its call
   type. Then offer a test call (**test-agent**).

## Change one

Find it with `list_agents`, read it with `get_agent`, then change only what was asked.

| To change | Use |
|---|---|
| Name, greeting, role, goal or steps | `update_agent`. Send the full list of steps, because it replaces them |
| Company name, opening hours, other business facts | `set_agent_facts` |
| Languages | `get_agent_languages`, then `set_agent_languages` |
| Voice | `get_agent_voice`, then `set_agent_voice` |
| How it recognises callers | `get_inbound_caller_lookup`, `set_inbound_caller_lookup` and `test_inbound_caller_lookup`. Read [references/inbound.md](references/inbound.md) first: this can send callers' numbers to another system |

If the agent sounds wrong on a call, use the table in
[references/fixing.md](references/fixing.md). Change one thing, test again, compare.

## Don't

- Don't put one person's name, amount or date in the role, goal or steps. Those are spoken to everyone.
- Don't add steps for identity checks, AI disclosure, opt-outs or call transfers. Breeze adds its own
  rules to every agent, and an agent can't transfer a call.
- Don't ask the person to choose the call type (sales, service or debt collection). Breeze works it out.
- Don't invent business facts such as prices or opening hours. Ask.

## Older names

`list_campaigns`, `get_campaign` and `create_campaign` are older names for `list_agents`, `get_agent` and
`create_agent_from_template`. In the tools, `campaign_id` means the agent.
