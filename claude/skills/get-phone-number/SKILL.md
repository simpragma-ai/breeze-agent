---
name: get-phone-number
description: Use when someone needs a phone number for a Breeze agent, wants customers to be able to ring an agent, asks which number their calls come from, or a launch was refused with CALLER_ID_REQUIRED. Covers finding, buying and connecting a number. Buying spends their credit and always needs their yes.
---

# Get a phone number

A workspace calls customers from its own number in its own country, and the same number can ring an agent
when people call it. Test calls need no number.

## Steps

1. **Check first:** `list_phone_numbers()`. They may already have one.
2. **Search:** `search_phone_numbers({country, area_code?})`, with country `GB` or `US`. Prefer an area code
   near the people being called.
3. **Get the quote:** `buy_phone_number({phone_number, campaign_id?})`, **without** `confirm`. Nothing is bought.
4. **Ask.** Show the number, the country and the monthly price from the quote, and wait for a clear yes to
   that number at that price.
5. **Buy:** the same call with `confirm: true`.
6. **Connect it** to an agent that answers calls, if you didn't pass `campaign_id`:
   `connect_phone_number({phone_number, campaign_id})`.

## Rules

- **Never send `confirm: true` without their yes in this conversation.** "Set everything up" is not a yes to
  spending money. One yes covers one number.
- **One agent answers each number.** Connecting replaces whoever answered before, so check
  `list_phone_numbers` and tell them which agent will stop answering.
- **Quote only the price the tools return.** The cost in search results is the carrier's figure, and may not
  be what they pay.

## Tell them before buying

- Rent is taken from their credit every month, starting on the day they buy.
- If the rent can't be taken for 14 days, they lose the number. `released_on_if_unpaid` shows the date.
- Before Breeze has approved the workspace, buying needs `campaign_id` and credit they added themselves.
  The number starts working after approval. An agent that calls people also needs company details in Studio
  first (`COMPANY_FIRST`).

## By country

- **UK:** some numbers need a UK address on file. If a purchase is refused for that, point them to Breeze
  support and don't keep trying other numbers.
- **India:** numbers can't be bought here. Businesses need a registered 140-series (sales) or 160-series
  (service) number, and Breeze helps with that directly: founders@simpragma.com.

Buying needs the **Call my phone** permission. If it is refused for that, they connect again and tick it.
