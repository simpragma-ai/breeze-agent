# Agents that answer calls

Create these with `direction: "inbound"`.

- **There is no list.** The caller isn't known beforehand, so don't make their name a `call` fact. What you
  ask the caller for (name, number, reason) is a `collect` fact. Business details are `agent` facts.
- **Write the steps around the caller:** find out why they called, answer from the facts, take a message
  when it can't answer, and say what happens next.
- **Never promise** a booking, quote, time or transfer the business hasn't given you.
- **It needs a number** before customers can reach it. `list_phone_numbers()` shows any they have and which
  agent answers each. A person sets one up in Breeze Studio → **Phone numbers**. Until then the owner can ring it with `ring_my_agent`.

## Recognising callers

By default, Breeze looks the caller up among the agent's own contacts. The business can use its own system
instead:

1. `get_inbound_caller_lookup({campaign_id})` shows the current setting.
2. `set_inbound_caller_lookup({campaign_id, mode: "webhook", webhook_url})` makes Breeze send each caller's
   phone number to that address and use the facts it returns.
3. `test_inbound_caller_lookup({campaign_id, phone})` tries one number. With a webhook this contacts their
   system once.

**Before step 2, tell the person that callers' phone numbers will be sent to that address, and get their
yes.** Use only an address they give you. If they have a key for it, they should set it in Studio rather
than paste it into the chat. Set `mode: "contacts"` to go back.

If their system doesn't answer in time, the call goes ahead with an unknown caller.
