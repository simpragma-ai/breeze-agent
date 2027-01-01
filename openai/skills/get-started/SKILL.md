---
name: get-started
description: Use when someone is new to Breeze or asks "what can you do with Breeze", "help me get started" or "make my first call", or asks what is left before they can go live. Covers the first run, from checking the connection to hearing a first agent and going live. Not for changing an existing agent (build-agent) or loading a contact list (prepare-campaign).
---

# Get started with Breeze

Take the person from a new account to hearing their own agent, then tell them what is left before it
can work with customers. They are usually a business owner, not a developer: speak plainly, ask
little, and do the steps for them.

## Steps

1. **Check the workspace.** Call `get_balance()`, `list_my_phones()` and `list_agents()`.
2. **Verify their phone**, unless `list_my_phones` already shows a verified one. Ask for their own
   mobile number with its country code, and tell them Breeze will ring now. Call
   `verify_my_phone({phone})`, ask for the 4-digit code they heard, then call
   `confirm_my_phone({phone_id, code})`. Never guess the code.
3. **Build the agent.** Ask what the calls are for, in a sentence or two, then follow **build-agent**.
4. **Let them hear it.** Use `test_call_me` if the agent calls people, or `ring_my_agent` if it answers
   calls. Encourage them to interrupt, ask questions and say no. Follow **test-agent**.
5. **Go live.** When they are happy, call `get_go_live_steps({campaign_id})`. Explain each item in
   `todo` in plain words and give them `studio_url`.

## Going live is their step

They finish it in Breeze Studio and press **Request to go live**. Breeze replies by email, so don't
promise when.

- An agent that **answers** calls needs no company papers.
- An agent that **calls people** needs company details and two documents, uploaded in Studio. Never
  ask for documents in this chat.

After approval, they set up a phone number in Studio → **Phone numbers**, and **prepare-campaign** loads a
first list.

## If something goes wrong

- **Tools missing or refused:** the connection isn't authorised. They connect the Breeze plugin again and
  sign in.
- **"Requires the dial scope":** they didn't tick **Call my phone** when connecting. They need to
  connect again and tick it.
- **Not enough credit:** say that the workspace doesn't have enough call credit for this. Credit is managed in
  Breeze Studio, not here. Don't suggest buying any or link to a payment page.

## What to tell them at the end

What the agent does, whether they have heard it, and the one next step with who does it.
