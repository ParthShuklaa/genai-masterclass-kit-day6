"""SOLUTION – RAG from scratch, complete (Tasks 1–6 solved). Compare with starter.py.
Run:  python exercises/solution.py        (from the kit folder)

The complete pipeline in plain Python (no LangChain, no vector DB).

The 6 steps of RAG, one function each:
  1. load_documents   – read the .txt files of a case study
  2. chunk_document   – split each document into sections, then into small overlapping pieces
  3. build_index      – turn every chunk into a vector (TF-IDF: word-based vectors)
  4. retrieve         – find the top-k chunks most similar to the question (with a minimum score)
  5. build_prompt     – grounded prompt: rules + numbered sources + question
  6. answer           – offline (pick the best sentence, with citation) or a real LLM via OpenRouter
"""
import os
import re
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# ---------------- SETTINGS (learners can change these) ----------------
CHUNK_SIZE = 400        # CHANGE: max characters per chunk (try 150 and 800)
CHUNK_OVERLAP = 80      # CHANGE: characters shared between neighbouring chunks
TOP_K = 3               # CHANGE: how many chunks to retrieve
MIN_SCORE = 0.12        # CHANGE: below this similarity we say "I don't know"
LLM_MODEL = "openai/gpt-4o-mini"   # CHANGE: any model id from openrouter.ai/models
# -----------------------------------------------------------------------

NOT_FOUND = "I don't know – that isn't covered in the documents I have."


# STEP 1 – Load the documents ---------------------------------------------
def load_documents(folder):
    """Read every .txt file in a folder. Returns a list of {'doc': name, 'text': text}."""
    docs = []
    for path in sorted(Path(folder).glob("*.txt")):
        text = path.read_text(encoding="utf-8")
        title = text.splitlines()[0].lstrip("# ").strip()      # first line is the title
        docs.append({"doc": title, "text": text})
    return docs


# STEP 2 – Chunk ------------------------------------------------------------
def chunk_document(doc, text, size=CHUNK_SIZE, overlap=CHUNK_OVERLAP):
    """Split by 'Section N' first (natural boundaries), then cut long sections into
    overlapping pieces. Every chunk remembers its document and section (= citation)."""
    chunks = []
    for para in re.split(r"\n+", text):          # one paragraph per line
        para = para.strip()
        match = re.match(r"Section (\d+)", para)
        if not match:                       # skip the title line and empty lines
            continue
        section = f"Section {match.group(1)}"
        start = 0
        while start < len(para):
            end = min(start + size, len(para))
            if end < len(para):             # don't cut a word in half
                space = para.rfind(" ", start, end)
                end = space if space > start else end
            chunks.append({"id": f"C{len(chunks) + 1}", "doc": doc, "section": section,
                           "text": para[start:end].strip()})
            if end >= len(para):
                break
            start = max(end - overlap, start + 1)
    return chunks


def chunk_all(docs, size=CHUNK_SIZE, overlap=CHUNK_OVERLAP):
    all_chunks = []
    for d in docs:
        all_chunks += chunk_document(d["doc"], d["text"], size, overlap)
    for i, c in enumerate(all_chunks, 1):  # unique ids across all documents
        c["id"] = f"C{i}"
    return all_chunks


# STEP 3 – Turn chunks into vectors ----------------------------------------
STOP_WORDS = set("a an the is are am was were be been i me my we our you your it its of to in on for "
                 "and or if do does did can could what which who whom how when where why this that "
                 "with by at from as about any all up out than then so not no will would should "
                 "must may get gets there their they them he she".split())


def tokenize(text):
    """Lower-case words with a light stem, so 'claims', 'claimed' and 'claim' match."""
    words = []
    for w in re.findall(r"[a-z0-9]+", text.lower()):
        if w in STOP_WORDS:
            continue
        for suffix in ("ing", "ed", "es", "s", "al", "ly"):
            if w.endswith(suffix) and len(w) - len(suffix) >= 4:
                w = w[: -len(suffix)]
                break
        words.append(w)
    return words


def build_index(chunks):
    """TF-IDF gives each chunk a vector of word weights (rare, specific words count more)."""
    vectorizer = TfidfVectorizer(tokenizer=tokenize, token_pattern=None, lowercase=False)
    matrix = vectorizer.fit_transform([c["text"] for c in chunks])
    return vectorizer, matrix


# STEP 4 – Retrieve the top-k similar chunks --------------------------------
def retrieve(question, chunks, index, k=TOP_K, min_score=MIN_SCORE):
    vectorizer, matrix = index
    scores = cosine_similarity(vectorizer.transform([question]), matrix)[0]
    ranked = scores.argsort()[::-1][:k]
    return [(chunks[i], round(float(scores[i]), 3)) for i in ranked if scores[i] >= min_score]


# STEP 5 – Grounded prompt -------------------------------------------------
def build_prompt(question, hits):
    sources = "\n".join(f"[{n}] ({c['doc']}, {c['section']}) {c['text']}"
                        for n, (c, _) in enumerate(hits, 1))
    return f"""You are a helpful company assistant.
Rules:
- Answer ONLY from the numbered sources below.
- After each fact, cite the source number like [1].
- If the sources don't contain the answer, reply exactly: "{NOT_FOUND}"

Sources:
{sources if sources else "(no relevant sources found)"}

Question: {question}
Answer:"""


# STEP 6 – Answer -------------------------------------------------------------
def answer_offline(question, hits, index):
    """No API key needed: return the source sentence most similar to the question (with citation).
    It only re-uses text from the sources, so it can't make anything up."""
    if not hits:
        return NOT_FOUND
    vectorizer, _ = index
    candidates = []          # (sentence shown, text used for matching, source number, chunk, chunk score)
    for n, (c, chunk_score) in enumerate(hits, 1):
        title_match = re.match(r"Section \d+ – ([^.]*)\.\s*", c["text"])
        title = title_match.group(1) if title_match else ""
        body = c["text"][title_match.end():] if title_match else c["text"]
        for sentence in re.split(r"(?<=[.!?])\s+", body):
            if sentence.strip():
                candidates.append((sentence.strip(), f"{title} {sentence}", n, c, chunk_score))
    sims = cosine_similarity(vectorizer.transform([question]),
                             vectorizer.transform([match for _, match, *_ in candidates]))[0]
    # sentence similarity + a little weight for how well its chunk matched
    best = max(range(len(candidates)), key=lambda i: sims[i] + 0.3 * candidates[i][4])
    sentence, _, n, c, _ = candidates[best]
    return f"{sentence} [{n}] ({c['doc']}, {c['section']})"


def answer_llm(prompt, model=LLM_MODEL):
    """Real LLM through OpenRouter. Needs OPENROUTER_API_KEY in a .env file."""
    from dotenv import load_dotenv
    from openai import OpenAI
    load_dotenv()
    client = OpenAI(base_url="https://openrouter.ai/api/v1", api_key=os.getenv("OPENROUTER_API_KEY"))
    reply = client.chat.completions.create(model=model, temperature=0,
                                           messages=[{"role": "user", "content": prompt}])
    return reply.choices[0].message.content


def has_api_key():
    try:
        from dotenv import load_dotenv
        load_dotenv()
    except ImportError:
        return False
    key = os.getenv("OPENROUTER_API_KEY", "")
    return key.startswith("sk-or-")


def ask(question, chunks, index, k=TOP_K, min_score=MIN_SCORE, use_llm=False):
    """The whole RAG pipeline for one question."""
    hits = retrieve(question, chunks, index, k, min_score)
    prompt = build_prompt(question, hits)
    if use_llm and hits:
        answer = answer_llm(prompt)
    else:
        answer = answer_offline(question, hits, index)
    return {"question": question, "hits": hits, "prompt": prompt, "answer": answer}


# STEP 7 – Evaluate (TASK 6) -------------------------------------------------
CASE_STUDY = "hr_policy_copilot"   # CHANGE: hr_policy_copilot | customer_support | insurance_claims

if __name__ == "__main__":
    import json
    folder = Path(__file__).resolve().parent.parent / "case_studies" / CASE_STUDY
    docs = load_documents(folder)
    chunks = chunk_all(docs)
    index = build_index(chunks)
    print(f"{len(docs)} documents -> {len(chunks)} chunks\n")

    questions = json.loads((folder / "questions.json").read_text(encoding="utf-8"))
    passed = 0
    for q in questions:
        result = ask(q["question"], chunks, index)
        top_doc = result["hits"][0][0]["doc"] if result["hits"] else None
        if q["expected_doc"] is None:
            ok = result["answer"].startswith("I don't know")
        else:
            ok = top_doc is not None and top_doc.startswith(q["expected_doc"])
        passed += ok
        print(("PASS" if ok else "FAIL"), "|", q["question"])
        print("      ", result["answer"][:110])
        print("       note:", q["note"], "\n")
    print(f"Score: {passed}/{len(questions)}")
