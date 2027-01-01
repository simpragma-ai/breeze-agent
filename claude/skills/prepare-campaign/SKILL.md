---
name: prepare-campaign
description: Use when someone wants a Breeze agent to call a list of people, has a spreadsheet of contacts, wants to launch, pause or resume a campaign, or asks when and whether calls are allowed (hours, holidays, other countries, do-not-call lists). Prepares everything and hands over to Breeze Studio, where a person launches. Not for test calls (test-agent) or reading results (understand-results).
---

# Prepare a calling campaign

You prepare the campaign. **A person launches it in Breeze Studio.** You have no tool that starts or
resumes calls to a list, so never say you have launched, scheduled or resumed one.

Talk about the **agent** and the **campaign**. In the tools, `campaign_id` is the agent and `run_id` is
the campaign.

## Steps

1. **Check the agent.** `get_agent_facts({campaign_id})` shows what it needs for each person and anything
   still missing. The owner should have heard it on a test call first.
2. **Create the campaign** with `create_run({campaign_id, run_name, ...})`. Leave out the days and hours to
   use the agent's own (new agents: Monday to Saturday, 09:00 to 19:00). Put a fact that is the same for
   everyone in `facts`.
3. **Check the list.** For a spreadsheet, send its column names and up to 10 rows to `check_list`. Tell the
   person about anything surprising.
4. **Load the people** with `add_contacts({campaign_id, run_id, contacts})`. Report everyone in
   `skipped_missing` and what they lack. Don't invent values.
5. **Confirm the count** with `get_run`.
6. **Hand over.** Give them the Studio link from `next_step`. There they see who will be called, when and
   the cost, confirm the lawful-calling statement, and press **Launch**.

Suggest a small first campaign of 10 to 20 people.

## Loading people

- Phone numbers need their country code, like `+447700900123`. One invalid or repeated number rejects the
  whole batch, and the reply says which.
- Breeze calls only within the workspace's own country.
- Write values as they should be spoken: "£950", "1 November".
- Leave out columns the agent shouldn't know.
- **`replace_existing: true` removes everyone already on that campaign first.** Use it only when the person
  asks to replace the list. Tell them how many people will be removed, and wait for their yes.

## Before they launch

Remind them that these are theirs to confirm, and never confirm them on their behalf:

- they have a lawful basis to call everyone on the list
- the list was checked against the do-not-call registers that apply, which **Breeze does not check**
- people who asked not to be called have been removed

## While it runs

- `pause_run` stops new calls. Use it when the person asks. If something looks wrong, say so and suggest it.
- They resume it in Studio.
- A campaign that "isn't calling" is usually waiting for allowed hours. `get_run` shows its schedule.

## If they ask to get round a rule

Calling at night, on a holiday or abroad: say it can't be done and why, and offer the nearest thing that
can. Read [references/calling-rules.md](references/calling-rules.md) for hours, limits and launch errors.
