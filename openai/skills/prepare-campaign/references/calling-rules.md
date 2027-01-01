# Calling rules

Breeze applies these on its servers to campaign calls. No tool can switch them off. This is guidance, not
legal advice.

## When calls can be made

Times are local to the person being called. Breeze works out the call type from the agent, and `get_agent`
shows it. If it looks wrong, make the agent's description clearer.

| | Sales | Debt collection | Service |
|---|---|---|---|
| **UK** | 08:00–21:00, no bank holidays | 08:00–21:00, no bank holidays | 08:00–21:00 |
| **US** | Mon–Fri 10:00–19:00, Sat 10:00–18:00, no Sundays or federal holidays | 08:00–21:00, no federal holidays | 08:00–21:00 |
| **India** | 09:00–21:00, no public holidays | 09:00–19:00, no public holidays | 09:00–21:00 |

A campaign's own days and hours can narrow these but never widen them. If someone launches outside the
allowed hours, people are held until calls are allowed.

## Other limits

- **How often:** at most 7 calls to one number in 7 days, and once a day for debt collection.
- **Own country only.**
- **Opt-outs:** a person who asks not to be called again goes on the workspace's do-not-call list, which is
  checked before every campaign call. Only a person signed in to Studio can take a number off.
- **India** needs a registered number: 160-series for service calls, 140-series for sales.

## When a launch is refused in Studio

| Code or message | What to do |
|---|---|
| `REVIEW_BLOCKED` | Breeze's check found something to change. Ask what it says, then fix it with **build-agent** |
| `SANDBOX_RESTRICTED` | Still in test mode. `get_go_live_steps` shows what is left |
| `CALLER_ID_REQUIRED` | They need a number in that country, set up in Studio → **Phone numbers** |
| `EMAIL_NOT_VERIFIED` | They click the link Breeze emailed them |
| `INSUFFICIENT_BALANCE` | Say there isn't enough call credit. It is managed in Studio, not here |
| `INTERNATIONAL_NOT_ALLOWED` | Some numbers are outside the workspace's country |
| `CONCURRENCY_LIMIT_EXCEEDED` | Lower the number of calls at once to the limit Studio shows |

Never remove people from a list to get a launch through without asking.
