# Solution steps – RAG from Scratch (Tasks B1–B6)

Read one step at a time. The full code is in `solution.py`; the line numbers below refer to the functions there.

## B1 – Chunk by section (`chunk_document`, `chunk_all`)

**Idea:** retrieval works on pieces, not whole documents. A section is a natural piece. Each chunk keeps `doc` and `section` so we can cite it.

```python
for para in re.split(r"\n+", text):          # one paragraph per line
    match = re.match(r"Section (\d+)", para)
    if not match:                             # skip the "# Title" line
        continue
    chunks.append({"doc": doc, "section": f"Section {match.group(1)}", "text": para})
```
**Stretch B7:** if a section is longer than `CHUNK_SIZE`, cut it into pieces of that size, starting each new piece `CHUNK_OVERLAP` characters before the previous one ended, so a sentence on the boundary appears in both.

**Check:** HR case study → 16 chunks; each prints its section.

## B2 – TF-IDF vectors + cosine similarity (`tokenize`, `build_index`)

**Idea:** turn each chunk into a vector of word weights. TF-IDF gives **rare, specific words** (probation, gift, flood) more weight than common words (days, employee). Cosine similarity measures how close the question's vector is to each chunk's vector (0 = nothing in common, 1 = identical).

```python
vectorizer = TfidfVectorizer(tokenizer=tokenize, token_pattern=None, lowercase=False)
matrix = vectorizer.fit_transform([c["text"] for c in chunks])
scores = cosine_similarity(vectorizer.transform([question]), matrix)[0]
```
`tokenize` removes stop words (the, is, can…) and trims endings (claims → claim, reported → report), so "report an accident" matches "Accidents must be reported".

**Check:** "How many days of sick leave do I get?" → Leave Policy, Section 3 first, score about 0.8.

## B3 – Top-k and a minimum score (`retrieve`)

```python
ranked = scores.argsort()[::-1][:k]                                   # best k chunk positions
return [(chunks[i], float(scores[i])) for i in ranked if scores[i] >= min_score]
```
**Why the minimum score:** without it, an out-of-scope question still gets "the best of the bad chunks", and the assistant answers confidently and wrongly.

**Check:** "What is the canteen menu today?" → empty list.

## B4 – Grounded prompt (`build_prompt`)

Three parts: **rules** (answer only from sources, cite [n], say I don't know), **numbered sources** with doc and section, and the **question**. Print it: this is exactly what an LLM would receive.

## B5 – Answer with a citation (`answer_offline`)

Without an LLM, we choose the source sentence most similar to the question (again with TF-IDF) and attach `[n] (doc, section)`. It can only repeat text from the sources, so it can't invent facts. It also can't **reason** (5000 > 2000), which is why B8 uses a real LLM.

## B6 – Evaluate (`__main__` block)

For each question in `questions.json`:
- if `expected_doc` is empty → PASS only if the answer starts with "I don't know"
- otherwise → PASS if the top retrieved chunk is from the expected document

**Expected scores with the solution:** HR 7/7 · Customer Support 6/7 · Insurance 7/7.

The Customer Support failure is on purpose: "How many leave days do employees get?" shares the word "days" with the delivery policy, so it scores above the minimum. A threshold alone can't fix word matches. Meaning-based embeddings (Day 2) and evaluation (later modules) help.

## Known limitations to discuss in class

| Question | Why it's hard | What fixes it |
|---|---|---|
| Gift worth 5000 | Needs a comparison (5000 > 2000) | A real LLM reading the sources (B8) |
| Drunk driving | Different words for the same idea | Meaning embeddings, synonyms |
| Order 4 days late | The offline picker can choose the wrong sentence | A real LLM, or better sentence scoring |
| Leave days (support data) | Word overlap with the wrong topic | Embeddings + a higher threshold + evaluation |
