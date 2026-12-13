# The Explorer app: a picture guide

This guide shows what you see in the GenAI Masterclass Explorer app and which code is behind each part.
It describes the Day 6 kit (`KIT_DAY.txt` = 6). The app shows tabs for Day 7 to Day 10 only in later kits.

> To see the diagrams in VS Code, open this file and press **Ctrl+K V**. VS Code's built-in preview shows
> Mermaid diagrams only if the **Markdown Preview Mermaid Support** extension is installed.

---

## 1. Screen map

The sidebar is on the left, and the five tabs are across the top in the order shown below.
Every change in the sidebar applies to every tab.

```mermaid
flowchart TD
    subgraph SB["Sidebar: the knobs (used by every tab)"]
        S1["Case study dropdown"]
        S2["Chunk size slider"]
        S3["Chunk overlap slider"]
        S4["Top-k chunks slider"]
        S5["Minimum score slider"]
        S7["API key status: green = found, grey = offline"]
        S6["Use a real LLM switch"]
        S7 -->|"switch works only when a key is found"| S6
    end

    subgraph T1["Tab 1: Day 6 · Graph"]
        G1["Who / which / rule question box"]
        G2["Hops to walk: 1 or 2"]
        G3["Answer"]
        G4["Nodes and amount found in the question"]
        G5["Graph facts list with citations G1, G2 ..."]
        G6["See the hybrid prompt (graph facts + text sources)"]
        G7["Graph picture, used facts in orange"]
        G1 --> G2
        G2 -->|"updates when you press Enter or change hops"| G3
        G3 --> G4 --> G5 --> G6
        G5 -->|"used facts are drawn orange"| G7
    end

    subgraph T2["Tab 2: Ask a question"]
        A1["Sample question dropdown"]
        A2["Your question box"]
        A3["Ask button"]
        A4["Answer, or a yellow I don't know"]
        A5["Retrieved chunks with score and citation"]
        A6["See the exact prompt sent to the LLM"]
        A1 -->|"fills in"| A2 --> A3 --> A4 --> A5 --> A6
    end

    subgraph T3["Tab 3: See the chunks"]
        C1["Table of every chunk: document, section, length, text"]
    end

    subgraph T4["Tab 4: Test all questions"]
        R1["Run all tests button"]
        R2["Passed count and pass / fail table"]
        R1 --> R2
    end

    subgraph T5["Tab 5: How it works"]
        H1["Six-step table with this case study's numbers"]
    end

    SB --> T1
    SB --> T2
    SB --> T3
    SB --> T4
    SB --> T5
```

---

## 2. What happens when I ask a question

This diagram follows a question typed in the **Day 6 · Graph** tab.
Streamlit runs `app.py` again from the top every time you change anything on screen.

```mermaid
sequenceDiagram
    autonumber
    actor U as User
    participant UI as Streamlit UI (app.py)
    participant GC as graph_core.py
    participant RC as rag_core.py
    participant LLM as LLM on OpenRouter (optional)

    UI->>RC: load_documents, chunk_all, build_index (uses the sidebar sliders)
    UI->>GC: load_graph(folder) reads graph.json
    U->>UI: Types a question, picks Hops, presses Enter
    UI->>GC: hybrid_ask(question, chunks, index, graph, k, min_score, hops, use_llm)
    GC->>GC: related_facts(question, graph, hops)
    GC->>RC: link_entities uses tokenize to match node aliases
    RC-->>GC: question words
    GC->>GC: find_amount, then condition_holds on each edge, then fact_sentence
    GC->>RC: retrieve(question, chunks, index, k, min_score)
    RC-->>GC: top-k text chunks with scores
    GC->>GC: build_hybrid_prompt(question, graph facts, chunks)
    alt LLM switch is on and something was found
        GC->>RC: answer_llm(prompt)
        RC->>LLM: chat.completions.create with the prompt
        LLM-->>RC: written answer
        RC-->>GC: answer text
    else Offline mode
        GC->>GC: graph_answer(facts) builds a cited answer from the facts
        GC->>RC: answer_offline(question, chunks, index), used only if there are no graph facts
        RC-->>GC: best source sentence with citation
    end
    GC-->>UI: answer, nodes found, amount, facts, prompt
    UI->>GC: to_dot(graph, used edges)
    GC-->>UI: picture of the graph
    UI-->>U: Answer, facts list, hybrid prompt, graph with orange edges
```

The **Ask a question** tab takes a shorter path that doesn't use `graph_core`.
When you press **Ask**, `rag_core.ask` runs `retrieve`, then `build_prompt`, then `answer_llm` or `answer_offline`.

---

## 3. Screen → code

| Where | What you see | File | Function / code behind it |
|---|---|---|---|
| Sidebar | Case study dropdown | app.py | `CASE_STUDIES` picks the folder; then `rag.load_documents`, `graph.load_graph` |
| Sidebar | Chunk size slider | rag_core.py | `chunk_all(docs, size, overlap)`; starts at `CHUNK_SIZE` |
| Sidebar | Chunk overlap slider | rag_core.py | `chunk_all`; starts at `CHUNK_OVERLAP` |
| Sidebar | Top-k chunks slider | rag_core.py | `retrieve(..., k, ...)`; starts at `TOP_K` |
| Sidebar | Minimum score slider | rag_core.py | `retrieve(..., min_score)`; starts at `MIN_SCORE` |
| Sidebar | API key status | rag_core.py | `has_api_key` |
| Sidebar | Use a real LLM switch | rag_core.py | `answer_llm` (OpenRouter); off = `answer_offline` |
| Day 6 · Graph | Question box | graph_core.py | `hybrid_ask` |
| Day 6 · Graph | Hops to walk (1 or 2) | graph_core.py | `hybrid_ask(..., hops)` → `related_facts` |
| Day 6 · Graph | Answer | graph_core.py / rag_core.py | `graph_answer`, or `rag.answer_offline`, or `rag.answer_llm` |
| Day 6 · Graph | Nodes found, Amount found | graph_core.py | `link_entities`, `find_amount` (called by `related_facts`) |
| Day 6 · Graph | Facts list [G1], [G2] with citation | graph_core.py | `related_facts`, `fact_sentence`; citation is each edge's `cite` in graph.json |
| Day 6 · Graph | See the hybrid prompt | graph_core.py | `build_hybrid_prompt` |
| Day 6 · Graph | Graph picture | graph_core.py | `to_dot`, drawn by `st.graphviz_chart` in app.py |
| Day 6 · Graph | "N nodes · M edges" line | graph_core.py | `load_graph` |
| Ask a question | Sample question dropdown | app.py | reads `questions.json` in the case-study folder |
| Ask a question | Your question box + Ask button | rag_core.py | `ask` |
| Ask a question | Answer | rag_core.py | `answer_offline` or `answer_llm` |
| Ask a question | Retrieved chunks | rag_core.py | `retrieve` |
| Ask a question | See the exact prompt | rag_core.py | `build_prompt` |
| See the chunks | Chunk table | rag_core.py | `chunk_all` |
| Test all questions | Run all tests, Passed, results table | app.py + rag_core.py | loop in app.py calls `rag.ask` per question and compares `expected_doc` |
| How it works | Six-step table | app.py | numbers come from `load_documents`, `chunk_all` and the sidebar |

---

## 4. Where learners change things

- **`HOPS`** (graph_core.py, default 1): how far the graph walk goes from the nodes in your question.
  The app always passes the **Hops to walk** button value, so editing `HOPS` doesn't change the screen. Use the button instead.
  2 hops brings in neighbouring facts, so more [G] lines and orange edges can appear.
- **`MAX_FACTS`** (graph_core.py, default 4): the most graph facts shown in the Graph tab.
  It caps the [G] lines in the answer, the facts list and the hybrid prompt, and the number of orange edges.
- **`TOP_K`** (rag_core.py, default 3): where the **Top-k chunks** slider starts.
  It sets how many chunks appear under "Retrieved chunks" and how many text sources go into the prompts.
- **`MIN_SCORE`** (rag_core.py, default 0.12): where the **Minimum score** slider starts.
  Higher means fewer chunks pass, so you get more yellow "I don't know" answers. Lower means more weak matches get through.
- **`graph.json`** (one per folder in `case_studies/`): the facts the Graph tab knows.
  New nodes and edges appear in the graph picture and in the "N nodes · M edges" line.
  `aliases` decide which words in a question light up a node. `cite` is the citation shown after each [G] fact.

After you edit a `.py` setting, save the file and click **Rerun** in the app (or restart it).
The app reads `graph.json` again every time it runs.
