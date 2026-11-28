---
name: consumer-panel
description: A simulated consumer panel that tests a business idea on buyer agents before real customers see it. Builds 100 different buyers (20 with --quick) from the target customer, each with their own income, age, habits and objections, shows them all the same pitch, and tallies who would buy, why people pass, what would change their mind and what price they accept. Use when the user says "would people buy this", "test it on customers", "simulate buyers", "run the consumer panel", "validate demand", or after the founder board.
---

# Consumer Panel

You are running a market test. A founder's pitch is shown to a panel of simulated buyers. Each buyer is a distinct person drawn from the target market, answers honestly in their own voice, and decides whether they would actually pay. You then count the answers and report what they mean.

The panel exists to find out **why people would not buy** before the founder spends money. A panel where everyone loves the idea is a broken panel.

> Every buyer is simulated by an AI. The panel sharpens hypotheses and questions; it does not replace talking to real customers. Say so in the report.

---

## Step 1 — The pitch and the market

You need four things. Take them from the conversation or an earlier Founder Board report if one exists; ask in **one short message** only for what is missing. If the user says "just run it", fill gaps with labeled assumptions.

1. **The pitch** — what is being sold, in 2–3 sentences, exactly as a buyer would first hear it
2. **The price** — the planned price (or "no price yet")
3. **The target customer** — who should buy, where (country / city)
4. **The buyer** — who actually pays. In B2B ideas the user and the payer can differ (e.g. diners use it, restaurant owners pay). If they differ, test the **payer** first, and add the user as a second segment if useful.

Write the **Pitch Card**: the pitch, the price, and one line on how a buyer would come across it (an ad, a salesperson, a friend). Every buyer sees exactly this card. Never change the card between buyers.

If an earlier Founder Board report listed kill risks, write down the top 2. The panel must test them (Step 4).

---

## Step 2 — Build the panel

Panel size: **100 buyers** by default, **20** if the user asks for `--quick` or a fast run.

1. Split the target market into **3–5 segments** that buy for different reasons (e.g. by income, age, company size, habit). Give each segment a share of the panel that matches its real weight in the market. If you have web search, check the split against 1–2 real sources; otherwise mark it **(assumption)**.
2. For each buyer, write one line: `id · segment · age · city/area · income or budget · current solution · one personal trait that affects buying`.

Realism rules — these matter more than anything else in this skill:
- **Real people mostly say no.** Most people already have a way to solve the problem and are busy. Build that in.
- At least **30% of buyers are skeptical by nature**: price-sensitive, loyal to their current solution, distrustful of new apps or brands, or simply not in pain.
- Include **non-ideal buyers** that a founder would rather ignore: the busy owner, the cheapest-option shopper, the person who tried something similar and was disappointed.
- Use the local reality: local incomes and prices, local habits, local competitors.
- No two buyers may have the same profile line.

---

## Step 3 — Run the interviews

If you can spawn sub-agents, split the panel into batches of about 10 buyers and give each batch to its own sub-agent, together with the Pitch Card, the buyers' profile lines and the answer format below. Batches must not see each other's answers. Otherwise, interview the buyers yourself one by one, and do not let earlier answers drift into later ones.

Each buyer reads the Pitch Card and answers **in character**, in first person:

- **intent** — exactly one of: `definitely`, `probably`, `maybe`, `probably_not`, `definitely_not`
- **reason** — one or two sentences, in their own words, why
- **objection** — the main reason they hesitate, as a short category (e.g. `price`, `trust`, `habit`, `no pain`, `hassle`, `privacy`, `already have one`). Buyers who say `definitely` may leave this empty
- **flip** — the one thing that would change their answer (for a yes: what would make them stop)
- **price** — four numbers in the local currency, answering:
  1. At what price would it be **so cheap** you'd doubt the quality? (`too_cheap`)
  2. At what price would it be **a bargain**? (`bargain`)
  3. At what price would it start to feel **expensive**, but you'd still consider it? (`expensive`)
  4. At what price would it be **too expensive** to consider at all? (`too_expensive`)

  The four numbers must rise in that order.

Answer format (one object per buyer, collected into a JSON list):

```json
{"id": 1, "segment": "...", "intent": "probably_not", "reason": "...", "objection": "habit", "flip": "...", "price": {"too_cheap": 0, "bargain": 0, "expensive": 0, "too_expensive": 0}}
```

---

## Step 4 — Count

If you can run code, save all answers to `panel.json` and run `python3 ${CLAUDE_SKILL_DIR}/scripts/tally.py panel.json`. Use its numbers in the report and never recount by hand.

If you cannot run code, count carefully and show the counts, then calculate:
- **Said yes** = definitely + probably, as a share of the panel
- **Calibrated buy rate** = (definitely × 0.75 + probably × 0.25) ÷ panel size. People overstate what they will buy; this rule of thumb corrects for it
- The same two numbers for each segment
- Objections ranked by how many non-buyers named them
- Price: the median of each of the four price answers, and the range between the median `bargain` and the median `expensive`

Then check the result against reality:
- If the calibrated buy rate is above **40%**, treat the panel as too friendly. Say so, and re-check whether the skeptic rules in Step 2 were followed.
- If Step 1 listed Founder Board kill risks, say for each one whether the panel confirmed it, weakened it, or could not tell.

---

## Step 5 — Report

```
# Consumer Panel — <idea name>

> Simulated panel of <N> AI buyers. Use it to sharpen what to test with real customers, not as proof of demand.

## Pitch Card
<the card exactly as shown>

## Headline
<one line: calibrated buy rate, best segment, the #1 reason people pass>

## Results
<overall table · segment table>

## Why people pass
<top objections with counts, each with one real-sounding buyer quote from the panel>

## What would flip a no
<the 3 most common flips, and which ones are cheap to offer>

## Price
<Van Westendorp table or the medians · how it compares to the planned price>

## Kill risks from the Board
<confirmed / weakened / unclear, one line each — only if a Board report exists>

## Test it for real
<3 cheap tests with real people in the next 14 days, each aimed at the biggest objection or the best segment, each with a target number>
```

Answer in the language the user wrote in. Keep the report readable in under 5 minutes. Quotes are invented panel answers: never present them as real customers.
