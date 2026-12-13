"""DAY 6 STARTER – a 'graph' lookup that runs, but answers badly.
Improve it one TASK at a time (exercises/day6/PROBLEM_STATEMENT.md) and re-run after each.

Run it:   python exercises/day6/graph_starter.py        (from the kit folder)
Done when: "Score: 6/6"
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from check import run_checks  # noqa: E402

# ---------------- SETTINGS ----------------
MAX_FACTS = 4          # CHANGE: how many facts to show in an answer
# -------------------------------------------


# STEP 1 – Load the graph (complete: nothing to change here) ----------------------------
def load_graph(folder):
    data = json.loads((Path(folder) / "graph.json").read_text(encoding="utf-8"))
    return {"nodes": {n["id"]: n for n in data["nodes"]}, "edges": data["edges"]}


# STEP 2 – Link the question to nodes ----------------------------------------------------
# TASK G1: this only matches a node if its FULL label is in the question ("Insurance claim"),
#          so "claim" alone finds nothing. Match on each node's "aliases" instead, word by word,
#          and ignore case and plurals (hint: rag_core.tokenize does both).
def link_entities(question, graph):
    q = question.lower()
    return [nid for nid, n in graph["nodes"].items() if n["label"].lower() in q]


# STEP 3 – Find the amount ------------------------------------------------------------------
# TASK G2: always None for now. Return the number in the question as a float:
#          "15000" -> 15000.0, "80,000" -> 80000.0, "5k" -> 5000.0.
def find_amount(question):
    return None


# STEP 4 – Walk the edges ---------------------------------------------------------------------
# TASK G3: rules with a "condition" (e.g. amount > 10000) are used even when they don't apply,
#          so you get BOTH "team lead" and "no extra approval". Keep an edge only if its condition
#          holds for the amount (operators: >, >=, <, <=).
# TASK G4: rank edges that touch TWO linked nodes first ("Basic plan" + "Flood"), then the rest.
def related_facts(question, graph):
    linked = link_entities(question, graph)
    facts = []
    for e in graph["edges"]:
        if e["from"] in linked or e["to"] in linked:
            facts.append(e)
    return facts[:MAX_FACTS]


# STEP 5 – Answer with citations ----------------------------------------------------------------
# TASK G5: facts are printed as raw ids ("refund -> team_lead"). Write a readable sentence with the
#          node labels and the relation, add the reason for a rule ("because 15,000 > 10,000"),
#          and end each fact with its citation, e.g. [G1] (Refunds and Returns, Section 3).
# TASK G6: when no fact is found, say "I don't know – that isn't covered in the documents I have."
def answer(question, folder):
    graph = load_graph(folder)
    facts = related_facts(question, graph)
    return " | ".join(f"{e['from']} -> {e['to']}" for e in facts)


if __name__ == "__main__":
    run_checks(6, answer)
