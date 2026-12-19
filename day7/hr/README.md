# EduHubSpot | Day 7 • Hybrid search
Fictional HR handbook. No credentials, packages or external actions. The two channels use original and glossary-normalized TF-IDF. This exercise uses no neural model or LLM. Scores are similarities.

## Run without coding
Upload HR_Hybrid_Search.ipynb to Colab. Run in order. Change the question and extra phrase in the form. The notebook carries its own data. Save a personal copy.
## Python 3.9 or newer
Extract the ZIP. In the extracted folder run these commands (use python3 on macOS/Linux).

    python demo.py
    python demo.py "I will present the report"
    python starter.py
    python -m unittest -v

The first command shows the reference result. The starter is intentionally incomplete. Pass alpha through to retrieve and restore the 0.08 cutoff. Rerun starter.py and check for 5/5. The unit tests cover the reference code. Edit hr.json to add phrases locally. Restart the script after each change.
## Submission
Record your comparison in observations.csv. Supply five new questions and test at least two weights. A result for “I will present the report” is a false positive. Explain how you might distinguish the two meanings. Only use the rule after confirming HR-1 applies. A score alone cannot authorize any action.
