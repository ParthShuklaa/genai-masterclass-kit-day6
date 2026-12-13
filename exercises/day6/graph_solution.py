"""DAY 6 SOLUTION – every task done. The full, commented version is graph_core.py in the kit folder.
Run it:   python exercises/day6/graph_solution.py        → "Score: 6/6"
"""
import sys
from pathlib import Path

KIT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(KIT)); sys.path.insert(0, str(KIT / "exercises"))
import graph_core  # noqa: E402
from check import run_checks  # noqa: E402


def answer(question, folder):
    graph = graph_core.load_graph(folder)
    result = graph_core.related_facts(question, graph, hops=1)        # G1–G4: link, amount, conditions, rank
    return graph_core.graph_answer(result) or "I don't know – that isn't covered in the documents I have."  # G5–G6


if __name__ == "__main__":
    run_checks(6, answer)
