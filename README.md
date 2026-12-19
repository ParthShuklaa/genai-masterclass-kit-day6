# [Start the guided capstone](capstone/START_HERE.md)

Run `python capstone/app.py` from the repository root. [Ten guided labs](capstone/LABS.md) · [Keep your work](capstone/UPDATE.md) · [Submission](capstone/PR_TEMPLATE.md)

# [Day 7 • Hybrid search and capstone starter](day7/README.md)

Run `python day7/gui/app.py` from this folder. See the [classroom guide](day7/README.md) for the HR notebook and six individual projects.

# GenAI Masterclass – Day 6: RAG + Graph RAG Explorer

A small teaching app that shows how an AI assistant answers questions from company documents.
It does this in two ways:

- **Text RAG** (Retrieval-Augmented Generation): find the document pieces most similar to the question,
  then answer only from them, with a citation.
- **Graph RAG**: store facts as links in a small knowledge graph ("a refund above INR 10,000 is approved by the team lead").
  The code checks number rules exactly instead of hoping the text search finds the right sentence.

Everything is plain Python with about 150 lines per core file, and no frameworks or vector databases.
It runs **offline with no API key**. You can switch on a real LLM through OpenRouter if you want.

> All company names, policies and data in this repo are **fictional** and made up for teaching.

---

## Contents

- [Quick start](#quick-start)
- [What you see in the app](#what-you-see-in-the-app)
- [How it works](#how-it-works)
- [The three case studies](#the-three-case-studies)
- [The knowledge graph format (graph.json)](#the-knowledge-graph-format-graphjson)
- [Settings you can change](#settings-you-can-change)
- [Exercises](#exercises)
- [Project structure](#project-structure)
- [Using a real LLM (optional)](#using-a-real-llm-optional)
- [Troubleshooting](#troubleshooting)

---

## Quick start

You need **Python 3.9 or newer**. On Windows, tick **"Add Python to PATH"** during install.

**Windows:** double-click `run_windows.bat`.

**Mac / Linux:**

```bash
chmod +x run_mac_linux.sh
./run_mac_linux.sh
```

The first run creates a private Python environment in `.venv` and installs the packages, which takes 1–3 minutes.
Your browser then opens the app at **http://localhost:8501**. To stop it, press **Ctrl+C** in the terminal window.

**Manual setup**, if you prefer:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate     Mac/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

Packages used: `streamlit`, `scikit-learn`, `python-dotenv`, `openai` (only needed for the optional LLM mode).

---

## What you see in the app

**Sidebar (applies to every tab)**

| Control | What it does |
|---|---|
| Case study | Picks one of the three fictional companies |
| Chunk size / Chunk overlap | How the documents are cut into pieces |
| Top-k chunks | How many pieces are retrieved for each question |
| Minimum score | Below this similarity, the assistant says "I don't know" instead of guessing |
| Use a real LLM | Switches from the offline answer picker to an LLM (needs an API key) |

**Tabs** (newest layer first)

| Tab | What it shows |
|---|---|
| **Day 6 · Graph** | Ask a who / which / rule question. You see the answer, which graph nodes and amount were found, the cited graph facts `[G1]`, `[G2]`, the hybrid prompt, and a picture of the graph with the used facts in **orange**. A **Hops** switch (1 or 2) decides how far the graph walk goes. |
| **Ask a question** | Classic text RAG: the answer, the retrieved chunks with scores and citations, and the exact prompt sent to the LLM. |
| **See the chunks** | A table of every chunk. Move the chunk sliders and watch it change. |
| **Test all questions** | Runs every sample question and checks that the right document came back first and that out-of-scope questions got "I don't know". |
| **How it works** | The six RAG steps with this case study's live numbers. |

A full picture guide with Mermaid diagrams (screen map, question flow, screen-to-code table) is in
[`diagrams/project_ui.md`](diagrams/project_ui.md).

---

## How it works

### Text RAG – `rag_core.py`

| Step | Function | What happens |
|---|---|---|
| 1. Load | `load_documents` | Read every `.txt` file of the case study |
| 2. Chunk | `chunk_all`, `chunk_document` | Split by `Section N`, then into overlapping pieces. Each piece remembers its document and section, which becomes the citation. |
| 3. Vectors | `build_index` | Turn each chunk into numbers with TF-IDF (word weights; rare words count more) |
| 4. Retrieve | `retrieve` | Find the top-k chunks most similar to the question, dropping any below the minimum score |
| 5. Prompt | `build_prompt` | Rules + numbered sources + question |
| 6. Answer | `answer_offline` / `answer_llm` | Offline: pick the best source sentence, with its citation, so it can't make anything up. Online: send the prompt to an LLM. |

### Graph RAG – `graph_core.py`

| Step | Function | What happens |
|---|---|---|
| 1. Load | `load_graph` | Read `graph.json` (nodes + edges, each edge with a citation) |
| 2. Link | `link_entities` | Find which nodes the question mentions, using each node's `aliases` |
| 3. Amount | `find_amount` | Pull a number out of the question: `15000`, `80,000`, `5k`, `2 lakh` |
| 4. Walk | `related_facts` | Collect edges around those nodes, and drop rules whose number condition doesn't fit |
| 5. Answer | `graph_answer` | Turn the matching facts into a cited answer |
| 6. Hybrid | `hybrid_ask` | Graph facts + text chunks in one grounded prompt |

```mermaid
flowchart LR
    Q["Question"] --> L["Find nodes and amount"]
    L --> W["Walk the graph, check number rules"]
    Q --> R["Retrieve similar text chunks"]
    W --> P["Hybrid prompt: graph facts + text sources"]
    R --> P
    P --> A["Cited answer (offline or LLM)"]
```

**Why a graph?** Ask *"Who approves a refund of 15000?"*. Text search finds the refund section, but it can't compare
15000 with 10,000. The graph stores that rule as an edge with a condition (`amount > 10000`), so the code compares the numbers.
Its answer starts with *"Refund is approved by Support team lead (because 15,000 > 10,000). [G1] (Refunds and Returns, Section 3)"*.

---

## The three case studies

Each folder in `case_studies/` has the policy documents (`.txt`), `questions.json` (7 test questions) and `graph.json`.

| Case study | Folder | Who asks | Documents | Graph size |
|---|---|---|---|---|
| **HR & IT Policy Copilot** (Nimbus Retail) | `hr_policy_copilot` | Employees | Leave, work from home, travel & expense, IT security, code of conduct | 23 nodes · 14 edges |
| **Customer Support Agent** (ShopKart) | `customer_support` | Customers, support staff | Refunds & returns, payments, delivery, escalation | 28 nodes · 17 edges |
| **Insurance Claims Assistant** (SecureDrive) | `insurance_claims` | Claims officers | Motor policy coverage, exclusions, claims process | 18 nodes · 18 edges |

Good questions to try in the Graph tab:

- *Who approves a refund of 15000?* (then try 4000, and no amount at all)
- *Can I accept a gift worth 5000 from a vendor?*
- *Who approves a claim of 80000?*
- *Is flood damage covered on the Basic plan?*

---

## The knowledge graph format (graph.json)

```json
{
  "nodes": [
    { "id": "refund",    "label": "Refund",            "type": "Process", "aliases": ["refund", "money back"] },
    { "id": "team_lead", "label": "Support team lead", "type": "Role",    "aliases": ["team lead"] }
  ],
  "edges": [
    {
      "from": "refund", "rel": "is approved by", "to": "team_lead",
      "cite": "Refunds and Returns, Section 3",
      "condition": { "param": "amount", "op": ">", "value": 10000 }
    }
  ]
}
```

| Field | Meaning |
|---|---|
| `id` | Short unique name, used by edges |
| `label` | Text shown in answers and in the graph picture |
| `type` | `Process`, `Role`, `Outcome`, `Limit`, `Rule`, `Situation`, … (sets the box colour) |
| `aliases` | Words a user might type. A node matches when all words of one alias appear in the question. |
| `rel` | The link. Read every edge as a sentence: **"<from label> <rel> <to label>"**. |
| `cite` | Document + section the fact comes from. Every edge needs one. |
| `condition` | Optional number rule: `param`, `op` (`>`, `>=`, `<`, `<=`, `==`), `value` |
| `note` | Optional extra text added to the fact |

**To add a fact:** copy an edge, change it, save `graph.json`, and refresh the app. The new fact appears in the graph and in answers.

---

## Settings you can change

Each file has a marked `SETTINGS` block at the top.

| Setting | File | Default | Effect |
|---|---|---|---|
| `CHUNK_SIZE` | `rag_core.py` | 400 | Starting value of the Chunk size slider |
| `CHUNK_OVERLAP` | `rag_core.py` | 80 | Starting value of the Chunk overlap slider |
| `TOP_K` | `rag_core.py` | 3 | Starting value of the Top-k slider: how many chunks are retrieved |
| `MIN_SCORE` | `rag_core.py` | 0.12 | Starting value of the Minimum score slider: higher means more "I don't know" |
| `LLM_MODEL` | `rag_core.py` | `openai/gpt-4o-mini` | Any model id from openrouter.ai/models |
| `HOPS` | `graph_core.py` | 1 | Default graph walk depth. The app uses its own Hops switch instead. |
| `MAX_FACTS` | `graph_core.py` | 4 | Most graph facts in an answer (and orange edges in the picture) |
| `graph.json` | `case_studies/*/` | – | The facts the Graph tab knows |

---

## Exercises

All tasks are in [`exercises/day6/PROBLEM_STATEMENT.md`](exercises/day6/PROBLEM_STATEMENT.md).
The Day 5 RAG tasks are in [`exercises/PROBLEM_STATEMENT.md`](exercises/PROBLEM_STATEMENT.md).

**Track A – no programming.** Use the app: ask questions at different amounts, switch Hops, try your own wording,
and add an edge to `graph.json`. Note what happens on the observation sheet.

**Track B – programmers.** Build graph lookup yourself in six tasks (G1–G6): link questions to nodes, find amounts,
check conditions, rank edges, write cited sentences, and say "I don't know" when there are no facts.

```bash
python exercises/day6/graph_starter.py     # starts at "Score: 0/6", improve it task by task
python exercises/day6/graph_solution.py    # reference solution → "Score: 6/6"
```

The Day 5 equivalents are `exercises/starter.py` and `exercises/solution.py`, explained step by step in
[`exercises/SOLUTION_STEPS.md`](exercises/SOLUTION_STEPS.md). Try first, then compare.

---

## Project structure

```
genai-masterclass-kit-day6/
├── README.md               ← this file
├── START_HERE.md           ← short getting-started note for learners
├── app.py                  ← the Explorer app (Streamlit)
├── rag_core.py             ← text RAG pipeline in plain Python
├── graph_core.py           ← graph RAG: load, link, find amount, walk, answer, hybrid
├── KIT_DAY.txt             ← which session's tabs to show (6)
├── requirements.txt
├── run_windows.bat         ← one-click start (Windows)
├── run_mac_linux.sh        ← one-click start (Mac/Linux)
├── .env.example            ← template for the optional OpenRouter key
├── case_studies/
│   ├── hr_policy_copilot/  ← 5 policy docs, questions.json, graph.json
│   ├── customer_support/   ← 4 policy docs, questions.json, graph.json
│   └── insurance_claims/   ← 3 policy docs, questions.json, graph.json
├── diagrams/
│   └── project_ui.md       ← Mermaid guide to the app's screens and code
└── exercises/
    ├── PROBLEM_STATEMENT.md, SOLUTION_STEPS.md   ← Day 5 tasks and walkthrough
    ├── starter.py, solution.py                   ← Day 5 RAG build-along
    ├── check.py                                  ← shared auto-checker
    └── day6/
        ├── PROBLEM_STATEMENT.md                  ← Day 6 tasks and homework
        ├── graph_starter.py                      ← Day 6 starter (Track B)
        └── graph_solution.py                     ← Day 6 solution
```

---

## Using a real LLM (optional)

1. Get an API key from [openrouter.ai](https://openrouter.ai).
2. Copy `.env.example` to `.env` and paste your key: `OPENROUTER_API_KEY=sk-or-...`
3. Restart the app. The sidebar shows **🟢 API key found**, and the **Use a real LLM** switch becomes available.

`.env` is listed in `.gitignore`. **Never commit it or show it on screen.**

Even with an LLM, the prompt tells the model to answer only from the given sources and graph facts, and to cite them.

---

## Troubleshooting

| Problem | Fix |
|---|---|
| "Python is not installed" | Install Python 3 and tick "Add Python to PATH", then run the script again |
| `UnicodeEncodeError: 'charmap' codec can't encode character` when running an exercise on Windows | Run `$env:PYTHONIOENCODING="utf-8"` in PowerShell (or `set PYTHONIOENCODING=utf-8` in cmd) first |
| Mac/Linux: `permission denied` | Run `chmod +x run_mac_linux.sh` once |
| Page doesn't open | Go to http://localhost:8501 yourself |
| Edited a `.py` setting but nothing changed | Save the file, then click **Rerun** in the app or restart it |
| A question finds no graph node | Add the user's word to that node's `aliases` in `graph.json` |
