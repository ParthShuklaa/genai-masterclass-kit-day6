# EduHubSpot | Build your individual capstone
20 December 2026 – 2 January 2027 • Suggested two-week plan • 30–45 minutes per study day

## 1. Start in the browser
Extract the whole ZIP and open the capstone folder. Install Python 3.9+ if needed. On Windows double-click Start_Windows.bat or run python app.py. On macOS/Linux run python3 app.py. If the browser stays closed, copy the local URL printed by Python. Leave the terminal open. Stop with Ctrl+C. No pip, model key or GPU needed.

Choose one project and select Open or resume. Read its first source. Follow each task, click Preview and inspect the output. Save and check records your entry even if it needs revision. Continue when the check passes. Return to an earlier module to improve it. You can close and resume on the same device. Back up my_work.

## 2. Choose a project
Use only fictional entries. Use the exact topic word in your first question. Treat these as separate simulated policies, not the Day 8 case clinic companies.

| Project | Starter question | Unit |
|---|---|---|
| HR | Can I accept a gift? | INR |
| Claims | What is the co-payment? | eligible bill in INR |
| Retail | Can I return an unopened item? | days since delivery |
| IT | How do I report a VPN outage? | minutes |
| Finance | What is the hotel limit? | INR per night |
| Learning | Am I ready for RAG? | quiz points |
| Banking | Who reviews a duplicate charge? | INR |
| Healthcare | Who schedules an appointment? | days of wait |
| Airlines | Who handles rebooking requests? | hours since purchase |
| Manufacturing | Who handles downtime requests? | minutes |

## 3. Work through the labs
See LABS.md for the full task list. No-code learners enter plain text and record observations. Developers can inspect the same functions in lab.py and core.py. For a coding challenge, implement the functions in practice.py and run python practice.py. The optional practice file is separate from the guided app. Run python -m unittest -v to test the supplied reference code.

- 20–21 Dec • Labs 1–3. Write a question, a grounded prompt and a chunking plan.
- 22–23 Dec • Labs 4–6. Find a passage, quote evidence and identify the reviewer.
- 24–25 Dec • Labs 7–8. Compare search settings, check the boundary and run your assistant. Try an unrelated query. The rule is for the first document only.
- 26 Dec, 19:00 IST • Lab 9. Predict five source IDs before testing. Include NONE. Review errors.
- 27 Dec, 19:00 IST • Lab 10. Compare approval, rejection and timeout. Demonstrate a safe stop.
- 28–30 Dec • Ask a peer to challenge your results. Correct mistakes and recheck.
- 31 Dec–2 Jan • Review your evidence, submit and rehearse a five-minute demonstration. This is a suggested completion window.

## 4. GitHub setup
Fork https://github.com/ParthShuklaa/genai-masterclass-kit-day6 under your account. Replace YOURHANDLE below. This works even if the fork initially has only main. Start in a fresh folder.

```sh
git clone https://github.com/YOURHANDLE/genai-masterclass-kit-day6.git
cd genai-masterclass-kit-day6
git remote add upstream https://github.com/ParthShuklaa/genai-masterclass-kit-day6.git
git fetch upstream
git switch -c capstone upstream/capstone
cd capstone
python app.py
```

If you started with the ZIP, follow UPDATE.md to restore your work in this clone. A GitHub account is needed only for publishing. If you already have capstone checked out, skip branch creation.

## 5. Unlock and submit
Once all ten checks pass, enter a unique alias such as your GitHub username. Click Create submission file. Review the generated JSON and follow the commands in the app from this capstone folder. A public pull request can expose every entry. Remove any personal information, real records or credentials and re-export. Stage only the generated file. Never push a secret or the entire working directory.

On GitHub select Compare across forks. Base repository ParthShuklaa/genai-masterclass-kit-day6, base branch capstone. Head repository your fork, compare branch project-DOMAIN-ALIAS. Confirm the changed file belongs to you. Paste the contents of PR_TEMPLATE.md into your description and fill in your answers. Submit the pull request and keep its URL. Do not merge it yourself.

The local gate validates structure and examples. It does not restrict GitHub permissions or guarantee correctness. The reviewer should use a clean trainer copy of verify.py with just the submitted JSON. Review the learner’s explanations and evidence. No model training, live approvals, external API calls or real financial decisions take place.
