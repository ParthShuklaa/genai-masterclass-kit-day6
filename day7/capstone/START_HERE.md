# EduHubSpot | Individual AI capstone
Choose ONE project. Keep your own copy. Use fictional information throughout.
All examples are teaching rules, not real policies. Only the first document in each domain has a numerical rule. Read the returned source before applying it. Similar words can return the wrong document.

## Start without installing Python
Open https://colab.research.google.com and upload EduHubSpot_Start_Here.ipynb. Run the first code cell, choose a domain in the form, and run the rest. For a shorter lab open one independent notebook from notebooks/. Each contains its own copy of the data. Changes to local JSON files do not sync to Colab.
## Run the browser lab
Extract the whole ZIP. With Python 3.9+ installed, double-click Run_Windows.bat or open a terminal here and run python app.py (macOS/Linux: python3 app.py). Open http://127.0.0.1:8765 and click Load project and reset after selecting your project. No pip install needed. Press Ctrl+C to stop. Inputs appear in browser history. Use dummy data only. Print your results before resetting.
## Pick a project
Project | Try this question | First value | Second value
---|---|---|---
hr | Can I accept a present? | 2000 | 2001
insurance | What is the cost share? | 50000 | 50001
retail | Can I send back this unopened item? | 7 | 8
it | Remote access outage | 30 | 31
finance | Lodging expense | 5000 | 5001
learning | Am I ready for retrieval augmented generation? | 70 | 71

## Individual milestones
1. Day 7, notebook 07. Try the question above at weight 1 and 0.5. Add five new phrases and repeat. Record the first source. Keep one example where keyword search should win.
2. Day 8, notebook 08. Leave the value blank, then try both values above. Explain the change. Test an unrelated question. For a harder task, write a second policy condition and test it manually.
3. Day 9, notebook 09. Prepare five unseen questions including an unrelated one. Write expected sources before running. Record actual results in submissions/observations.csv. Count correct first sources divided by total questions. Review one error. The five built-in checks are examples only.
4. Day 10, notebook 10. Demonstrate one supported answer and one unsupported request. Show the reviewer and what happens on timeout. Submit your CSV, one screenshot, and a limitation. Present in five minutes.

## Developer path
Run python starter.py hr (replace hr with your project). Complete the TODOs. The initial starter deliberately uses keywords only. Aim for 5/5, a request for missing data, the lower rule at the limit, and approval only for approve. Write tests for your changes. python -m unittest -v checks the reference implementation, not your starter. The browser app uses core.py. Edit domains/<project>.json to persist domain changes and restart the server. For a challenge add plural forms to the glossary and test ambiguous queries.
## How the lab works
01–02 prepare inputs and prompts. 03–04 chunk text and build TF-IDF vectors. 05–06 retrieve evidence and follow a two-hop review path. 07–10 cover the four milestones above. This standalone offline kit uses rules and excerpts, no hosted LLM, learned embeddings or live agent. It does not send messages or make real decisions.
## Need help?
Share your project, notebook cell or step, expected result and observed result. Remove personal details. If Python setup fails, use Colab. For the first review bring one question and one screenshot.
