# Day 5 (Sat 12 Dec) – RAG from Scratch: Problem Statement

**Goal for today:** every learner can explain the 6 steps of RAG and has seen them work on a real case study.
Programmers also build the pipeline themselves.

## The three case studies (all fictional)

Each one is a small version of a capstone project. Pick one today and keep it as your capstone starting point.

| Case study | Who asks | Documents | Tricky questions to watch | Grows into capstone |
|---|---|---|---|---|
| **HR & IT Policy Copilot** (Nimbus Retail) | Employees | Leave, WFH, travel, IT security, code of conduct | "Can I accept a gift worth 5000?" needs reasoning (limit is 2000) | Capstone 1: answers with citations + raises leave/IT requests with approval |
| **Customer Support Agent** (ShopKart) | Customers / support staff | Refunds, payments, delivery, escalation | "Who approves a refund of 15000?" needs human approval | Capstone 2: routes tickets, drafts replies, pauses for refunds |
| **Insurance Claims Assistant** (SecureDrive) | Claims officers | Coverage, exclusions, claims process | "Is damage covered if I was driving drunk?" uses different words from the document | Capstone 4: document intelligence with figures and approvals |

Every case study folder has the documents (`.txt`) and `questions.json` with 7 test questions: direct, reworded, needs reasoning, and out of scope.

---

## Track A – No programming: explore with the working app

Start the app (see `START_HERE.md`), then do these tasks and note your observations in the table below.

| # | Task | What to notice |
|---|---|---|
| A1 | Pick your case study. Ask the first 3 sample questions. Open **Retrieved chunks** each time | The answer always comes from a chunk, with a citation |
| A2 | Ask the **out-of-scope** question (the last sample) | It says "I don't know" instead of guessing. Why? Look at the scores |
| A3 | Open **See the chunks**. Move **Chunk size** to 150, then 800 | How many chunks now? Which size gives cleaner answers? |
| A4 | Set **Top-k** to 1, then 6. Ask a question that needs reasoning | More chunks = more context, but also more noise |
| A5 | Move **Minimum score** to 0.40, then 0.02. Ask the out-of-scope question again | Too high = refuses good questions; too low = answers bad ones |
| A6 | Open **Test all questions** → Run all tests | Which failed? Read the note: is it a word-match problem or a reasoning problem? |
| A7 | Write 2 new questions for your case study that a real user would ask | Do they work? If not, which step failed: chunk, retrieve or answer? |

**Observation sheet** (copy into your notes)

| Task | What I tried | What happened | Why I think it happened |
|---|---|---|---|
| A1 | | | |
| A2 | | | |
| A3 | | | |
| A4 | | | |
| A5 | | | |
| A6 | | | |
| A7 | | | |

---

## Track B – Programmers: build it from the starter

`exercises/starter.py` runs, but it's a poor RAG: whole documents as chunks, word counting, always one result, no rules, no citations.
Improve it one task at a time. **Run the file after every task** and compare the output.

| # | Task | Done when |
|---|---|---|
| B1 | **Chunk by section.** One chunk per "Section N" line, keeping `doc` and `section` | `11+ chunks` printed for HR; each chunk shows its section |
| B2 | **Vectors.** Replace word counting with TF-IDF + cosine similarity (scikit-learn) | "sick leave" question returns the Sick leave section first |
| B3 | **Top-k + minimum score.** Return up to `TOP_K = 3` chunks; drop chunks below `MIN_SCORE` | Out-of-scope question returns an empty list |
| B4 | **Grounded prompt.** Rules + numbered sources with doc and section + question | Print the prompt: you can see [1], [2] and the "I don't know" rule |
| B5 | **Answer with citation.** Best sentence + `[n] (doc, section)`; "I don't know" if no hits | Answers are one sentence with a citation |
| B6 | **Evaluate.** Load `questions.json`, print PASS/FAIL per question and a total score | A score like `7/7` is printed |
| B7 *(stretch)* | Add **overlap** so long sections are split into overlapping pieces | Set chunk size 150 and check no sentence is lost |
| B8 *(stretch)* | Call a real LLM via OpenRouter with your prompt (key in `.env`) | The "gift worth 5000" question gets a reasoned answer |

**Hints:** `TfidfVectorizer` and `cosine_similarity` from scikit-learn; `re.match(r"Section (\d+)", line)`; `scores.argsort()[::-1][:k]`.

Stuck for more than 10 minutes on a task? Read that step in `SOLUTION_STEPS.md`, then close it and write the code yourself.

---

## Homework (due before Sun 13 Dec, 7 PM)

1. **Everyone:** add **one new document** to your case study folder (3–4 sections, same format: `# Title` line, then `Section 1 – Title. text...`). Write **5 test questions** for it in `questions.json`, including 1 out-of-scope. Run the tests and screenshot the result.
2. **Track A:** fill in the observation sheet and write 3 lines: which step of RAG matters most for your case study, and why.
3. **Track B:** finish B1–B6. Then make the **"drunk driving"** question pass. Hint: it fails because the words differ ("drunk" vs "under the influence of alcohol"). Try adding a synonym list, or try sentence-transformer embeddings from Day 2.
4. **Capstone thinking (everyone, 5 lines):** for your chosen case study, which questions need **graph-style links** (who approves, what depends on what)? We build that on Sun 13 Dec.

Share your screenshot and notes in the group by Sunday 6 PM. Two learners will present at the start of Sunday's session.
