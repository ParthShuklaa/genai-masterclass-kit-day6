# START HERE – GenAI Masterclass kit (Day 6, Sun 13 Dec 2026)

There are two ways to use this kit. Pick the one that suits you.

## New today (Day 6 – Graph RAG)

graph_core.py, a graph.json per case study, a Graph tab in the app, exercises/day6. The app opens with today's tab first. Today's tasks: `exercises/day6/PROBLEM_STATEMENT.md`.

## Track A – No programming needed: run the working app

1. **Install Python** (once): https://www.python.org/downloads/ → during install, tick **"Add Python to PATH"**.
2. **Unzip** this folder somewhere simple, e.g. `Documents\genai-masterclass-kit-day6`.
3. **Windows:** double-click **`run_windows.bat`**.
   **Mac/Linux:** open Terminal in this folder and run `chmod +x run_mac_linux.sh` then `./run_mac_linux.sh`.
4. The first run takes 1–3 minutes. Your browser then opens the app at **http://localhost:8501**.
5. Follow the **Track A tasks** in `exercises/day6/PROBLEM_STATEMENT.md`.
6. To stop the app, close the browser tab and press **Ctrl+C** in the black window.

No API key is needed. The app works offline.

## Track B – Programmers: build it yourself

1. Open this folder in VS Code, or use the Colab notebook shared in the Day 5 folder.
2. Read `exercises/day6/PROBLEM_STATEMENT.md`.
3. Start from the starter file in `exercises/day6/`. It runs as is, but it's a very basic version. Your tasks improve it step by step.
4. Stuck? `exercises/SOLUTION_STEPS.md` explains each step, and `exercises/solution.py` is the full answer. Try first, then compare.

## What's inside

```
genai-masterclass-kit-day6/
├── START_HERE.md            ← this file
├── run_windows.bat          ← Track A: double-click to run the app (Windows)
├── run_mac_linux.sh         ← Track A: run the app (Mac/Linux)
├── app.py                   ← the Explorer app (Streamlit)
├── rag_core.py              ← the full RAG pipeline in plain Python (~150 lines)
├── case_studies/            ← 3 fictional case studies, each with documents + test questions
│   ├── hr_policy_copilot/
│   ├── customer_support/
│   └── insurance_claims/
├── exercises/
│   ├── PROBLEM_STATEMENT.md ← tasks for both tracks + homework
│   ├── starter.py           ← Track B boilerplate (runs, but basic)
│   ├── solution.py          ← full solution
│   └── SOLUTION_STEPS.md    ← step-by-step explanation of the solution
├── requirements.txt
└── .env.example             ← optional: OpenRouter key for a real LLM
```

All company names and data in this kit are fictional.
