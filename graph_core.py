"""Day 6 – Graph RAG: a small knowledge graph next to the text index.

Text RAG finds *similar text*. A graph stores *facts and links*: who approves what,
what needs what, which plan covers which risk. Rules with numbers ("above INR 10,000")
are stored as edges with a condition, so the code can compare numbers exactly.

The 5 steps of graph lookup, one function each:
  1. load_graph       – read graph.json (nodes + edges, each edge with its citation)
  2. link_entities    – find which nodes the question talks about
  3. find_amount      – pull a number out of the question ("15000", "80,000", "5k")
  4. related_facts    – walk the edges around those nodes, keep only rules that apply
  5. graph_answer     – turn the matching facts into a cited answer
And one function that combines both worlds:
  6. hybrid_ask       – graph facts + text chunks in one grounded prompt
"""
import json
import operator
import re
from pathlib import Path

import rag_core as rag

# ---------------- SETTINGS (learners can change these) ----------------
HOPS = 1               # CHANGE: 1 = only edges touching the question's nodes, 2 = also their neighbours
MAX_FACTS = 4          # CHANGE: how many graph facts go into the answer and the prompt
# -----------------------------------------------------------------------

OPS = {">": operator.gt, ">=": operator.ge, "<": operator.lt, "<=": operator.le, "==": operator.eq}


# STEP 1 – Load the graph -------------------------------------------------
def load_graph(folder):
    """Read graph.json from a case-study folder. Returns {'nodes': {id: node}, 'edges': [...]}."""
    data = json.loads((Path(folder) / "graph.json").read_text(encoding="utf-8"))
    return {"nodes": {n["id"]: n for n in data["nodes"]}, "edges": data["edges"]}


# STEP 2 – Which nodes does the question mention? ----------------------------
def link_entities(question, graph):
    """A node matches when every word of one of its aliases appears in the question
    (after the same light stemming that rag_core uses, so 'refunds' matches 'refund')."""
    q_words = set(rag.tokenize(question))
    found = []
    for node in graph["nodes"].values():
        for alias in node["aliases"]:
            alias_words = rag.tokenize(alias)
            if alias_words and all(w in q_words for w in alias_words):
                found.append(node["id"])
                break
    return found


# STEP 3 – Find an amount in the question ------------------------------------
def find_amount(question):
    """'15000', '15,000', 'INR 80,000', '5k' -> a number. None if there isn't one."""
    match = re.search(r"(\d[\d,]*(?:\.\d+)?)\s*(k|lakh|lakhs)?\b", question.lower())
    if not match:
        return None
    value = float(match.group(1).replace(",", ""))
    unit = match.group(2)
    if unit == "k":
        value *= 1_000
    elif unit in ("lakh", "lakhs"):
        value *= 100_000
    return value


def condition_holds(edge, amount):
    """Edges without a condition always apply. Edges with one apply only if the amount fits.
    If the question has no amount, conditional edges are kept but marked as 'depends'."""
    cond = edge.get("condition")
    if not cond:
        return True
    if amount is None:
        return None          # unknown: we show it as "depends on the amount"
    return OPS[cond["op"]](amount, cond["value"])


# STEP 4 – Walk the graph ------------------------------------------------------
def related_facts(question, graph, hops=HOPS, max_facts=MAX_FACTS):
    """Collect edges around the linked nodes. An edge touching two linked nodes ranks
    highest (e.g. 'Basic plan' + 'Flood'). Rules whose number doesn't fit are dropped."""
    linked = link_entities(question, graph)
    amount = find_amount(question)
    frontier, seen = set(linked), set(linked)
    scored = {}
    for hop in range(hops):
        next_frontier = set()
        for i, edge in enumerate(graph["edges"]):
            ends = {edge["from"], edge["to"]}
            touching = ends & frontier
            if not touching:
                continue
            holds = condition_holds(edge, amount)
            if holds is False:
                continue
            rel_match = len(set(rag.tokenize(edge["rel"])) & set(rag.tokenize(question)))
            score = len(ends & set(linked)) * 2 + (1 if holds else 0) + rel_match - hop
            scored[i] = max(scored.get(i, -99), score)
            next_frontier |= ends - seen
        seen |= next_frontier
        frontier = next_frontier
    ranked = sorted(scored, key=lambda i: -scored[i])[:max_facts]
    facts = []
    for i in ranked:
        edge = graph["edges"][i]
        facts.append({"edge": edge, "text": fact_sentence(edge, graph, amount),
                      "applies": condition_holds(edge, amount)})
    return {"linked": linked, "amount": amount, "facts": facts}


def fact_sentence(edge, graph, amount=None):
    a = graph["nodes"][edge["from"]]["label"]
    b = graph["nodes"][edge["to"]]["label"]
    text = f"{a} {edge['rel']} {b}"
    cond = edge.get("condition")
    if cond:
        rule = f"{cond['param']} {cond['op']} {cond['value']:,}"
        if amount is None:
            text += f" (only when {rule})"
        else:
            text += f" (because {amount:,.0f} {cond['op']} {cond['value']:,})"
    if edge.get("note"):
        text += f" – note: {edge['note']}"
    return text + "."


# STEP 5 – Answer from the graph ----------------------------------------------
def graph_answer(result):
    """Cited answer from graph facts alone. No facts -> None (fall back to text RAG)."""
    if not result["facts"]:
        return None
    lines = [f"{f['text']} [G{n}] ({f['edge']['cite']})" for n, f in enumerate(result["facts"], 1)]
    if any(f["applies"] is None for f in result["facts"]):
        lines.append("Tell me the amount to get one exact answer.")
    return "\n".join(lines)


# STEP 6 – Hybrid: graph facts + text chunks in one grounded prompt -----------------
def build_hybrid_prompt(question, graph_result, hits):
    facts = "\n".join(f"[G{n}] {f['text']} ({f['edge']['cite']})"
                      for n, f in enumerate(graph_result["facts"], 1)) or "(no graph facts)"
    sources = "\n".join(f"[{n}] ({c['doc']}, {c['section']}) {c['text']}"
                        for n, (c, _) in enumerate(hits, 1)) or "(no text sources)"
    return f"""You are a helpful company assistant.
Rules:
- Use the graph facts for who/what/which-rule questions; they already apply the numbers.
- Use the text sources for details. Answer ONLY from the facts and sources below.
- Cite like [G1] for graph facts and [1] for text sources.
- If nothing below answers the question, reply exactly: "{rag.NOT_FOUND}"

Graph facts:
{facts}

Text sources:
{sources}

Question: {question}
Answer:"""


def hybrid_ask(question, chunks, index, graph, k=rag.TOP_K, min_score=rag.MIN_SCORE,
               hops=HOPS, use_llm=False):
    """Graph first; text RAG for the details. If the graph has nothing, it is plain RAG."""
    g = related_facts(question, graph, hops)
    hits = rag.retrieve(question, chunks, index, k, min_score)
    prompt = build_hybrid_prompt(question, g, hits)
    if use_llm and (g["facts"] or hits):
        answer = rag.answer_llm(prompt)
    else:
        answer = graph_answer(g) or rag.answer_offline(question, hits, index)
    return {"question": question, "graph": g, "hits": hits, "prompt": prompt, "answer": answer}


def to_dot(graph, highlight=()):
    """Graphviz text for the app's graph view. Highlighted edges are drawn bold and orange."""
    lines = ["digraph G {", 'rankdir=LR; node [shape=box, style="rounded,filled", fillcolor="#F5F2EC", '
             'fontname="Arial", fontsize=10]; edge [fontname="Arial", fontsize=9, color="#888888"];']
    colors = {"Role": "#DCEBFA", "Outcome": "#E6F4E1", "Limit": "#FFF1D6", "Rule": "#FFF1D6"}
    for n in graph["nodes"].values():
        label = n["label"].replace('"', "'")
        lines.append(f'"{n["id"]}" [label="{label}", fillcolor="{colors.get(n["type"], "#F5F2EC")}"];')
    for e in graph["edges"]:
        rel = e["rel"] + (f"\\n{e['condition']['param']} {e['condition']['op']} {e['condition']['value']:,}"
                          if e.get("condition") else "")
        style = ', color="#D9772B", penwidth=2.5' if e in highlight else ""
        lines.append(f'"{e["from"]}" -> "{e["to"]}" [label="{rel}"{style}];')
    return "\n".join(lines + ["}"])
