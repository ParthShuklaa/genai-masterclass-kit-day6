# EduHubSpot • Hybrid search lab
Extract everything first. Use Python 3.9 or newer. Windows users can double-click Start_Windows.bat or run python app.py. On macOS/Linux run python3 app.py from this folder. No package installation, API key or internet required. A browser opens on your own machine. If needed, copy the printed URL. Stop with Ctrl+C.

## Classroom exercise (15 minutes)
1. Choose Banking. Ask the group to predict what matches “Money deducted twice”. Inspect the three titles under the table. The glossary connects the phrase to “duplicate transaction”.
2. Set the keyword weight to 1 and press Compare. The hybrid result disappears. Try 0 and 0.5. Inspect how the hybrid score changes. The glossary is a manually supplied association.
3. Click the second example to see an exact title match. Try Lunar eclipse to demonstrate no relevant results. Set Top K to 1 or 2 with “card transfer” in Banking to see the difference. Top K limits returned results, not the raw score table.
4. Type “charged twice” into the query and compare. Add “charged twice” as a synonym and compare again. Use Print results to save evidence. Switching domains resets the form. Extra phrases last only in that search form. Use fictional queries because browser history can retain them.
5. Choose another domain. Ask whether the suggested mapping is always valid. For example, remote work can fail for reasons other than VPN access. These are illustrative document labels only. Do not use the results for real decisions.
6. Submit your expected source, actual result, two weights, one unrelated question and one misleading match.

## Developer exercise
Edit domains.csv and restart to change the permanent sample data. Use a unique short alphanumeric code. Each row defines three titles and one phrase pair. Add another domain and rerun python test_lab.py. Trace app.py → search.py → index.html. Both channels calculate cosine similarity over TF-IDF vectors. One channel uses the original text and the other rewrites listed phrases. No LLM or neural embeddings are used. The cutoff excludes zero scores even at 0.
