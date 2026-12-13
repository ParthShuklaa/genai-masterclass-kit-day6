"""STARTER – a very basic 'RAG' that runs, but answers badly.
Your job (see PROBLEM_STATEMENT.md): improve it one TASK at a time and re-run after each task.

Run it:   python exercises/starter.py        (from the kit folder)
"""
import json
import re
from pathlib import Path

# ---------------- SETTINGS ----------------
CASE_STUDY = "hr_policy_copilot"   # CHANGE: hr_policy_copilot | customer_support | insurance_claims
# -------------------------------------------

KIT = Path(__file__).resolve().parent.parent
FOLDER = KIT / "case_studies" / CASE_STUDY


# STEP 1 – Load the documents (complete: nothing to change here) -----------
def load_documents(folder):
    docs = []
    for path in sorted(Path(folder).glob("*.txt")):
        text = path.read_text(encoding="utf-8")
        title = text.splitlines()[0].lstrip("# ").strip()
        docs.append({"doc": title, "text": text})
    return docs


# STEP 2 – Chunk --------------------------------------------------------------
# TASK 1: right now each WHOLE document is one chunk, so answers are long and vague.
#         Split each document into one chunk per "Section N" line, and keep the
#         section name, so we can cite it later (e.g. "Leave Policy, Section 2").
def chunk_documents(docs):
    chunks = []
    for d in docs:
        chunks.append({"id": f"C{len(chunks) + 1}", "doc": d["doc"], "section": "whole document",
                       "text": d["text"]})
    return chunks


# STEP 3 + 4 – Score and retrieve ----------------------------------------------
# TASK 2: this counts shared words, so common words like "the" and "days" win.
#         Replace it with TF-IDF vectors + cosine similarity (scikit-learn), so rare,
#         specific words count more.
# TASK 3: it always returns exactly 1 chunk, even when nothing matches.
#         Return the top-k chunks (TOP_K = 3) and drop any chunk below a minimum score.
def retrieve(question, chunks):
    q_words = set(re.findall(r"[a-z0-9]+", question.lower()))
    scored = []
    for c in chunks:
        c_words = set(re.findall(r"[a-z0-9]+", c["text"].lower()))
        scored.append((c, len(q_words & c_words)))
    scored.sort(key=lambda pair: pair[1], reverse=True)
    return scored[:1]


# STEP 5 – Prompt ---------------------------------------------------------------
# TASK 4: this prompt has no rules. Add rules: answer only from the sources,
#         cite sources as [1], [2]..., and say "I don't know" when the answer isn't there.
#         Number each source and show its document and section.
def build_prompt(question, hits):
    context = "\n".join(c["text"] for c, _ in hits)
    return f"{context}\n\nQuestion: {question}"


# STEP 6 – Answer ----------------------------------------------------------------
# TASK 5: this returns the first 150 characters of the top chunk, with no citation.
#         Return the single most relevant sentence plus its citation,
#         e.g. "Up to 10 unused annual leave days can be carried forward... [1] (Leave Policy, Section 2)".
#         If retrieve() found nothing, return "I don't know".
def answer(question, hits):
    top_chunk = hits[0][0]
    return top_chunk["text"][:150] + "..."


# STEP 7 – Evaluate -----------------------------------------------------------------
# TASK 6: this only prints answers. Load the case study's questions.json, check whether
#         the expected document came back first (or "I don't know" for out-of-scope
#         questions), and print a pass/fail table with a total score.
if __name__ == "__main__":
    docs = load_documents(FOLDER)
    chunks = chunk_documents(docs)
    print(f"{len(docs)} documents -> {len(chunks)} chunks\n")
    questions = json.loads((FOLDER / "questions.json").read_text(encoding="utf-8"))
    for q in questions[:3]:
        hits = retrieve(q["question"], chunks)
        print("Q:", q["question"])
        print("A:", answer(q["question"], hits), "\n")
