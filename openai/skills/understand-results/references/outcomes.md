# Outcomes

After each call Breeze picks one outcome. An agent has its own outcomes plus these standard ones, which
can't be removed:

| Code | Group | When |
|---|---|---|
| `CALLBACK_REQUESTED` | callback | asked to be called at another time |
| `HUMAN_REQUESTED` | follow_up | asked for a person |
| `OPTED_OUT` | failure | asked not to be called again |
| `WRONG_PERSON` | failure | someone else answered |
| `NO_RESPONSE` | failure | voicemail, silence or nothing usable |
| `OTHER` | failure | anything else |
| `ALREADY_PAID` | positive | debt collection only |
| `DISPUTE` | follow_up | debt collection only |

## Groups

| Group | Means | What happens |
|---|---|---|
| `positive` | the call achieved its goal | nothing more |
| `callback` | call again later | **Breeze rings them again itself**, within the calling rules |
| `follow_up` | a person should follow up | nothing automatic |
| `failure` | ended without the goal | nothing more |

Use `callback` only when another automated call is right. If they want a person, use `follow_up`. Tell the
business before adding a `callback` outcome, because it leads to more calls.

## Example

```
update_agent({campaign_id, outcomes: [
  {code: "WILL_PAY_ON_TIME", group: "positive", meaning: "Will pay by the due date"},
  {code: "CANT_PAY_YET", group: "follow_up", meaning: "Wants to pay but can't by the due date"}
]})
```

Pass the agent's whole list, because it replaces the old one. The standard outcomes are added for you.

## A good list

1. It fits this job. Appointment outcomes on a payment agent score everything as `OTHER`.
2. Each outcome leads to a different next step. Otherwise merge them.
3. "I'll try" is not a yes. Give it its own outcome.
4. It is short: 3 to 6 of the agent's own.
5. Codes stay the same when their meaning does. Renaming one splits the results.

Once a person edits the list, Breeze stops replacing it and offers a suggestion in `get_agent` instead.
