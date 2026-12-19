# Day 7 • Hybrid search workshop

Open the repository root in VS Code. These standalone exercises use Python 3.9+ and its standard library. The Day 6 Streamlit app stays at the root.

## 1. Run the ten-domain demo
```sh
python day7/gui/app.py
```
The browser opens automatically. Start with Banking. Search for “Money deducted twice” and compare α = 1 and 0.5. Try “charged twice” before and after adding that synonym. Stop with Ctrl+C.

Read gui/domains.csv → gui/app.py (search) → gui/search.py (retrieve) → gui/index.html. Both channels use TF-IDF cosine similarity. The second rewrites known phrases using a glossary. Check the raw scores before applying the cutoff.

## 2. Explain the HR case
```sh
python day7/hr/demo.py
python day7/hr/starter.py
```
Open hr/HR_Hybrid_Search.ipynb for a step-by-step walkthrough. Show why “present” helps find a gift but also matches “I will present the report”. Fix the two TODOs in the starter.

## 3. Continue an individual project
```sh
python day7/capstone/app.py
```
Visit http://127.0.0.1:8765 and choose a domain. The six-project app is separate from the ten-domain title search. For coding practice, run the following from the repository root in a second terminal.
```sh
python day7/capstone/starter.py hr
```
Choose hr, insurance, retail, it, finance or learning. Focus on the Day 7 search function and notebook 07. Later notebooks are optional previews. Record five original questions in capstone/submissions/observations.csv and explain one false match.

## Check the reference implementations
```sh
python day7/gui/test_lab.py
python day7/hr/test_demo.py
python -m unittest discover -s day7/capstone
```
