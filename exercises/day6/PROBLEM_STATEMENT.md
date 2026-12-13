# Day 6 (Sun 13 Dec 2026) – Graph RAG: Problem Statement, Case Studies & Homework

**Goal for today:** Who approves what? Facts and links that text search can't hold.

**Today's kit:** `genai-masterclass-kit-day6.zip` (everything from earlier sessions plus: graph_core.py, a graph.json per case study, a Graph tab in the app, exercises/day6). **Colab:** `Day6_Graph_RAG_BuildAlong.ipynb`.

## Your case study

Keep the case study you picked on Day 5: **HR & IT Policy Copilot** (Nimbus Retail), **Customer Support Agent** (ShopKart) or **Insurance Claims Assistant** (SecureDrive). All data is fictional. Each session adds one layer to it.

## Track A – No programming: explore with the working app

Start the app (see `START_HERE.md`: double-click `run_windows.bat`), then do these tasks and fill the observation sheet.

| # | Task | What to notice |
|---|---|---|
| A1 | Start the Day 6 app (run_windows.bat). Open **Day 6 · Graph**. Ask the sample question. | The orange arrows are the facts used in the answer |
| A2 | Ask the who-approves question with 3 amounts (below, at, above the limit) | Only the rule that fits the amount is used |
| A3 | Ask the same question with no amount | Both rules are shown, plus 'Tell me the amount' |
| A4 | Switch **Hops to walk** to 2 | More facts appear: useful context or noise? |
| A5 | Ask in your own words ('money back', 'present from a supplier') | Which node matched? If none, which alias is missing? |
| A6 | Open `case_studies/<yours>/graph.json`, copy an edge, change it, save, refresh the app | Your new fact appears in the graph and in answers |


**Observation sheet** (copy into your notes)

| Task | What I tried | What happened | Why I think it happened |
|---|---|---|---|
| A1 |  |  |  |
| A2 |  |  |  |
| A3 |  |  |  |
| A4 |  |  |  |
| A5 |  |  |  |
| A6 |  |  |  |

## Track B – Programmers: build it yourself

Start from `exercises/day6/` in the kit (or the Colab notebook). The starter runs as is, but it's basic. Each task improves it; re-run after every task. Stuck for 10 minutes? Read the matching function in the kit's solution file, close it, then write it yourself.

| Task | What to do | Done when |
|---|---|---|
| G1 | Link questions to nodes using aliases and the tokenizer | 'claim' finds 'Insurance claim' |
| G2 | Find the amount: '15000', '80,000', '5k' | Returns 15000.0, 80000.0, 5000.0 |
| G3 | Keep a rule edge only if its condition holds | 15000 → team lead only, not both |
| G4 | Rank edges that touch two linked nodes first | 'Basic' + 'Flood' → 'does not cover' first |
| G5 | Write readable cited sentences with the reason | '… (because 15,000 > 10,000) [G1] (Refunds…, Section 3)' |
| G6 | No facts → 'I don't know' | Score: 6/6 |

## Homework

1. **Everyone:** add 3 edges to your case study's `graph.json` (at least one with a number condition) and 3 questions that use them. Share a screenshot of the answers in the group by **Sat 19 Dec, 6 PM**.
2. **Track A:** for one of your questions, write 3 lines: which nodes matched, which rule applied, and why.
3. **Track B:** finish G1–G6, then make *Who approves a refund?* (no amount) reply with one sentence that asks for the amount.
4. **Capstone thinking:** list 10 facts in your case study that are links (X approves Y, Z needs W, plan P covers risk R).


Two learners (one per track) present their homework at the start of the next session.
