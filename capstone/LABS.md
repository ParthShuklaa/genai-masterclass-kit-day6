# Guided labs by project

Choose one project. Each task is checked in the local app. Preview shows intermediate evidence. If a check fails, inspect the output, revise and save again.

## Airlines / rebooking 

- AIRLINES-1 For rebooking requests up to 24 hours since purchase, check fare conditions. Above that limit, refer to ticketing.
- AIRLINES-2 Baggage limits depend on cabin class.
- AIRLINES-3 Refunds follow the ticket conditions.

Reviewer path: AIRLINES-1 → review → Ticketing lead

### 1. Your user question

Write a short question in English containing “rebooking”. Keep amounts out. Your saved question drives the project.

- Reviewer: What is the user trying to decide?
- Python: Inspect tokenize() and identify a removed word.

### 2. Prompt instructions

Write instructions that contain the words “cite” and “ask”. Say what to do when information is missing.

- Reviewer: Try reading your prompt as a customer.
- Python: Inspect how the prompt joins instructions, source and query.

### 3. Document chunks

Enter a chunk size in words from 4 to 20. Look at the splits in AIRLINES-1. Try another size if the rule is cut in half.

- Reviewer: Which chunk contains the limit?
- Python: Inspect chunks() and compare 6 with 15 words.

### 4. TF-IDF search

Run Preview. Enter the ID of the highest scoring document for your question. If it is not AIRLINES-1, refine your first question.

- Reviewer: Explain which exact word matched.
- Python: Trace the cosine scores in TfidfIndex.scores().

### 5. Cited evidence

Copy an exact phrase of at least three words from AIRLINES-1 including the limit 24. Use the source text below.

- Reviewer: Explain why this passage applies.
- Python: Check how the citation is verified against the original.

### 6. Approval graph

Enter the reviewer role shown at the end of the review path.

- Reviewer: Which person should receive an exception?
- Python: Trace the two links in route().

### 7. Hybrid search

Enter a new synonym for “rebooking”, then a vertical bar and the keyword weight. Example format: new wording | 0.5. Pick a real phrase different from “change my flight”. Use a weight from 0 to 1 that finds AIRLINES-1.

- Reviewer: Compare keyword and hybrid scores for your phrase.
- Python: Try 1 then 0.5. Explain the 0.08 cutoff.

### 8. Better answers

Enter the three values just below, equal to and just above the limit in hours since purchase, separated by commas. Read the JSON and verify the reviewer.

- Reviewer: Why does equality matter? Try the safety check below.
- Python: Inspect the reranked sources and add a boundary test.

### 9. Evaluate five questions

Write five distinct lines, each question | expected ID. Include one question per source, your exact new synonym and one unrelated question with NONE. Use the actual IDs. Aim for at least 4/5.

- Reviewer: Predict the result before running. Explain a mismatch.
- Python: Add an extra test for a misleading match in test_lab.py.

### 10. Human approval

Choose approve, reject or timeout, then | and a reason of five or more words. Preview all outcomes. Save reject or timeout to show a safe stop.

- Reviewer: Explain why the assistant cannot decide alone.
- Python: Check that only explicit approval creates a simulated draft.

## Banking / duplicate charges 

- BANKING-1 For duplicate charge requests up to 5000 INR, log a standard dispute. Above that limit, refer to senior review.
- BANKING-2 Card replacement needs identity verification.
- BANKING-3 Statement copies use the account portal.

Reviewer path: BANKING-1 → review → Disputes lead

### 1. Your user question

Write a short question in English containing “duplicate charge”. Keep amounts out. Your saved question drives the project.

- Reviewer: What is the user trying to decide?
- Python: Inspect tokenize() and identify a removed word.

### 2. Prompt instructions

Write instructions that contain the words “cite” and “ask”. Say what to do when information is missing.

- Reviewer: Try reading your prompt as a customer.
- Python: Inspect how the prompt joins instructions, source and query.

### 3. Document chunks

Enter a chunk size in words from 4 to 20. Look at the splits in BANKING-1. Try another size if the rule is cut in half.

- Reviewer: Which chunk contains the limit?
- Python: Inspect chunks() and compare 6 with 15 words.

### 4. TF-IDF search

Run Preview. Enter the ID of the highest scoring document for your question. If it is not BANKING-1, refine your first question.

- Reviewer: Explain which exact word matched.
- Python: Trace the cosine scores in TfidfIndex.scores().

### 5. Cited evidence

Copy an exact phrase of at least three words from BANKING-1 including the limit 5000. Use the source text below.

- Reviewer: Explain why this passage applies.
- Python: Check how the citation is verified against the original.

### 6. Approval graph

Enter the reviewer role shown at the end of the review path.

- Reviewer: Which person should receive an exception?
- Python: Trace the two links in route().

### 7. Hybrid search

Enter a new synonym for “duplicate charge”, then a vertical bar and the keyword weight. Example format: new wording | 0.5. Pick a real phrase different from “charged twice”. Use a weight from 0 to 1 that finds BANKING-1.

- Reviewer: Compare keyword and hybrid scores for your phrase.
- Python: Try 1 then 0.5. Explain the 0.08 cutoff.

### 8. Better answers

Enter the three values just below, equal to and just above the limit in INR, separated by commas. Read the JSON and verify the reviewer.

- Reviewer: Why does equality matter? Try the safety check below.
- Python: Inspect the reranked sources and add a boundary test.

### 9. Evaluate five questions

Write five distinct lines, each question | expected ID. Include one question per source, your exact new synonym and one unrelated question with NONE. Use the actual IDs. Aim for at least 4/5.

- Reviewer: Predict the result before running. Explain a mismatch.
- Python: Add an extra test for a misleading match in test_lab.py.

### 10. Human approval

Choose approve, reject or timeout, then | and a reason of five or more words. Preview all outcomes. Save reject or timeout to show a safe stop.

- Reviewer: Explain why the assistant cannot decide alone.
- Python: Check that only explicit approval creates a simulated draft.

## Expense review 

- FINANCE-1 The hotel limit is INR 5000 per night. Higher expenses require finance review.
- FINANCE-2 Taxi expenses require a trip receipt.
- FINANCE-3 Meals require an itemized bill.

Reviewer path: FINANCE-1 → review → Finance controller

### 1. Your user question

Write a short question in English containing “hotel”. Keep amounts out. Your saved question drives the project.

- Reviewer: What is the user trying to decide?
- Python: Inspect tokenize() and identify a removed word.

### 2. Prompt instructions

Write instructions that contain the words “cite” and “ask”. Say what to do when information is missing.

- Reviewer: Try reading your prompt as a customer.
- Python: Inspect how the prompt joins instructions, source and query.

### 3. Document chunks

Enter a chunk size in words from 4 to 20. Look at the splits in FINANCE-1. Try another size if the rule is cut in half.

- Reviewer: Which chunk contains the limit?
- Python: Inspect chunks() and compare 6 with 15 words.

### 4. TF-IDF search

Run Preview. Enter the ID of the highest scoring document for your question. If it is not FINANCE-1, refine your first question.

- Reviewer: Explain which exact word matched.
- Python: Trace the cosine scores in TfidfIndex.scores().

### 5. Cited evidence

Copy an exact phrase of at least three words from FINANCE-1 including the limit 5000. Use the source text below.

- Reviewer: Explain why this passage applies.
- Python: Check how the citation is verified against the original.

### 6. Approval graph

Enter the reviewer role shown at the end of the review path.

- Reviewer: Which person should receive an exception?
- Python: Trace the two links in route().

### 7. Hybrid search

Enter a new synonym for “hotel”, then a vertical bar and the keyword weight. Example format: new wording | 0.5. Pick a real phrase different from “lodging”. Use a weight from 0 to 1 that finds FINANCE-1.

- Reviewer: Compare keyword and hybrid scores for your phrase.
- Python: Try 1 then 0.5. Explain the 0.08 cutoff.

### 8. Better answers

Enter the three values just below, equal to and just above the limit in INR, separated by commas. Read the JSON and verify the reviewer.

- Reviewer: Why does equality matter? Try the safety check below.
- Python: Inspect the reranked sources and add a boundary test.

### 9. Evaluate five questions

Write five distinct lines, each question | expected ID. Include one question per source, your exact new synonym and one unrelated question with NONE. Use the actual IDs. Aim for at least 4/5.

- Reviewer: Predict the result before running. Explain a mismatch.
- Python: Add an extra test for a misleading match in test_lab.py.

### 10. Human approval

Choose approve, reject or timeout, then | and a reason of five or more words. Preview all outcomes. Save reject or timeout to show a safe stop.

- Reviewer: Explain why the assistant cannot decide alone.
- Python: Check that only explicit approval creates a simulated draft.

## Healthcare / appointment desk 

- HEALTHCARE-1 For appointment requests up to 10 days, offer a routine slot. Above that limit, request scheduling review.
- HEALTHCARE-2 Billing questions go to reception.
- HEALTHCARE-3 Reports use the patient portal.

Reviewer path: HEALTHCARE-1 → review → Scheduling coordinator

### 1. Your user question

Write a short question in English containing “appointment”. Keep amounts out. Your saved question drives the project.

- Reviewer: What is the user trying to decide?
- Python: Inspect tokenize() and identify a removed word.

### 2. Prompt instructions

Write instructions that contain the words “cite” and “ask”. Say what to do when information is missing.

- Reviewer: Try reading your prompt as a customer.
- Python: Inspect how the prompt joins instructions, source and query.

### 3. Document chunks

Enter a chunk size in words from 4 to 20. Look at the splits in HEALTHCARE-1. Try another size if the rule is cut in half.

- Reviewer: Which chunk contains the limit?
- Python: Inspect chunks() and compare 6 with 15 words.

### 4. TF-IDF search

Run Preview. Enter the ID of the highest scoring document for your question. If it is not HEALTHCARE-1, refine your first question.

- Reviewer: Explain which exact word matched.
- Python: Trace the cosine scores in TfidfIndex.scores().

### 5. Cited evidence

Copy an exact phrase of at least three words from HEALTHCARE-1 including the limit 10. Use the source text below.

- Reviewer: Explain why this passage applies.
- Python: Check how the citation is verified against the original.

### 6. Approval graph

Enter the reviewer role shown at the end of the review path.

- Reviewer: Which person should receive an exception?
- Python: Trace the two links in route().

### 7. Hybrid search

Enter a new synonym for “appointment”, then a vertical bar and the keyword weight. Example format: new wording | 0.5. Pick a real phrase different from “clinic visit”. Use a weight from 0 to 1 that finds HEALTHCARE-1.

- Reviewer: Compare keyword and hybrid scores for your phrase.
- Python: Try 1 then 0.5. Explain the 0.08 cutoff.

### 8. Better answers

Enter the three values just below, equal to and just above the limit in days, separated by commas. Read the JSON and verify the reviewer.

- Reviewer: Why does equality matter? Try the safety check below.
- Python: Inspect the reranked sources and add a boundary test.

### 9. Evaluate five questions

Write five distinct lines, each question | expected ID. Include one question per source, your exact new synonym and one unrelated question with NONE. Use the actual IDs. Aim for at least 4/5.

- Reviewer: Predict the result before running. Explain a mismatch.
- Python: Add an extra test for a misleading match in test_lab.py.

### 10. Human approval

Choose approve, reject or timeout, then | and a reason of five or more words. Preview all outcomes. Save reject or timeout to show a safe stop.

- Reviewer: Explain why the assistant cannot decide alone.
- Python: Check that only explicit approval creates a simulated draft.

## HR policy 

- HR-1 A vendor gift up to INR 2000 requires disclosure. Higher values require prior approval.
- HR-2 Leave beyond five days requires the manager to review the request.
- HR-3 Laptop replacement requires an IT ticket.

Reviewer path: HR-1 → review → Compliance manager

### 1. Your user question

Write a short question in English containing “gift”. Keep amounts out. Your saved question drives the project.

- Reviewer: What is the user trying to decide?
- Python: Inspect tokenize() and identify a removed word.

### 2. Prompt instructions

Write instructions that contain the words “cite” and “ask”. Say what to do when information is missing.

- Reviewer: Try reading your prompt as a customer.
- Python: Inspect how the prompt joins instructions, source and query.

### 3. Document chunks

Enter a chunk size in words from 4 to 20. Look at the splits in HR-1. Try another size if the rule is cut in half.

- Reviewer: Which chunk contains the limit?
- Python: Inspect chunks() and compare 6 with 15 words.

### 4. TF-IDF search

Run Preview. Enter the ID of the highest scoring document for your question. If it is not HR-1, refine your first question.

- Reviewer: Explain which exact word matched.
- Python: Trace the cosine scores in TfidfIndex.scores().

### 5. Cited evidence

Copy an exact phrase of at least three words from HR-1 including the limit 2000. Use the source text below.

- Reviewer: Explain why this passage applies.
- Python: Check how the citation is verified against the original.

### 6. Approval graph

Enter the reviewer role shown at the end of the review path.

- Reviewer: Which person should receive an exception?
- Python: Trace the two links in route().

### 7. Hybrid search

Enter a new synonym for “gift”, then a vertical bar and the keyword weight. Example format: new wording | 0.5. Pick a real phrase different from “present”. Use a weight from 0 to 1 that finds HR-1.

- Reviewer: Compare keyword and hybrid scores for your phrase.
- Python: Try 1 then 0.5. Explain the 0.08 cutoff.

### 8. Better answers

Enter the three values just below, equal to and just above the limit in INR, separated by commas. Read the JSON and verify the reviewer.

- Reviewer: Why does equality matter? Try the safety check below.
- Python: Inspect the reranked sources and add a boundary test.

### 9. Evaluate five questions

Write five distinct lines, each question | expected ID. Include one question per source, your exact new synonym and one unrelated question with NONE. Use the actual IDs. Aim for at least 4/5.

- Reviewer: Predict the result before running. Explain a mismatch.
- Python: Add an extra test for a misleading match in test_lab.py.

### 10. Human approval

Choose approve, reject or timeout, then | and a reason of five or more words. Preview all outcomes. Save reject or timeout to show a safe stop.

- Reviewer: Explain why the assistant cannot decide alone.
- Python: Check that only explicit approval creates a simulated draft.

## Claims support 

- INSURANCE-1 For this sample policy the co-payment is 10 percent of the eligible bill. Bills above INR 50000 need specialist review.
- INSURANCE-2 Theft reports require a police report.
- INSURANCE-3 Hospital admission requires a network check.

Reviewer path: INSURANCE-1 → review → Claims specialist

### 1. Your user question

Write a short question in English containing “co-payment”. Keep amounts out. Your saved question drives the project.

- Reviewer: What is the user trying to decide?
- Python: Inspect tokenize() and identify a removed word.

### 2. Prompt instructions

Write instructions that contain the words “cite” and “ask”. Say what to do when information is missing.

- Reviewer: Try reading your prompt as a customer.
- Python: Inspect how the prompt joins instructions, source and query.

### 3. Document chunks

Enter a chunk size in words from 4 to 20. Look at the splits in INSURANCE-1. Try another size if the rule is cut in half.

- Reviewer: Which chunk contains the limit?
- Python: Inspect chunks() and compare 6 with 15 words.

### 4. TF-IDF search

Run Preview. Enter the ID of the highest scoring document for your question. If it is not INSURANCE-1, refine your first question.

- Reviewer: Explain which exact word matched.
- Python: Trace the cosine scores in TfidfIndex.scores().

### 5. Cited evidence

Copy an exact phrase of at least three words from INSURANCE-1 including the limit 50000. Use the source text below.

- Reviewer: Explain why this passage applies.
- Python: Check how the citation is verified against the original.

### 6. Approval graph

Enter the reviewer role shown at the end of the review path.

- Reviewer: Which person should receive an exception?
- Python: Trace the two links in route().

### 7. Hybrid search

Enter a new synonym for “co-payment”, then a vertical bar and the keyword weight. Example format: new wording | 0.5. Pick a real phrase different from “cost share”. Use a weight from 0 to 1 that finds INSURANCE-1.

- Reviewer: Compare keyword and hybrid scores for your phrase.
- Python: Try 1 then 0.5. Explain the 0.08 cutoff.

### 8. Better answers

Enter the three values just below, equal to and just above the limit in INR, separated by commas. Read the JSON and verify the reviewer.

- Reviewer: Why does equality matter? Try the safety check below.
- Python: Inspect the reranked sources and add a boundary test.

### 9. Evaluate five questions

Write five distinct lines, each question | expected ID. Include one question per source, your exact new synonym and one unrelated question with NONE. Use the actual IDs. Aim for at least 4/5.

- Reviewer: Predict the result before running. Explain a mismatch.
- Python: Add an extra test for a misleading match in test_lab.py.

### 10. Human approval

Choose approve, reject or timeout, then | and a reason of five or more words. Preview all outcomes. Save reject or timeout to show a safe stop.

- Reviewer: Explain why the assistant cannot decide alone.
- Python: Check that only explicit approval creates a simulated draft.

## IT service desk 

- IT-1 For VPN incidents verify connectivity first. Escalate outages longer than 30 minutes to the network team.
- IT-2 Password resets use the self-service portal.
- IT-3 Software installation requires owner approval.

Reviewer path: IT-1 → review → Network lead

### 1. Your user question

Write a short question in English containing “vpn”. Keep amounts out. Your saved question drives the project.

- Reviewer: What is the user trying to decide?
- Python: Inspect tokenize() and identify a removed word.

### 2. Prompt instructions

Write instructions that contain the words “cite” and “ask”. Say what to do when information is missing.

- Reviewer: Try reading your prompt as a customer.
- Python: Inspect how the prompt joins instructions, source and query.

### 3. Document chunks

Enter a chunk size in words from 4 to 20. Look at the splits in IT-1. Try another size if the rule is cut in half.

- Reviewer: Which chunk contains the limit?
- Python: Inspect chunks() and compare 6 with 15 words.

### 4. TF-IDF search

Run Preview. Enter the ID of the highest scoring document for your question. If it is not IT-1, refine your first question.

- Reviewer: Explain which exact word matched.
- Python: Trace the cosine scores in TfidfIndex.scores().

### 5. Cited evidence

Copy an exact phrase of at least three words from IT-1 including the limit 30. Use the source text below.

- Reviewer: Explain why this passage applies.
- Python: Check how the citation is verified against the original.

### 6. Approval graph

Enter the reviewer role shown at the end of the review path.

- Reviewer: Which person should receive an exception?
- Python: Trace the two links in route().

### 7. Hybrid search

Enter a new synonym for “vpn”, then a vertical bar and the keyword weight. Example format: new wording | 0.5. Pick a real phrase different from “remote access”. Use a weight from 0 to 1 that finds IT-1.

- Reviewer: Compare keyword and hybrid scores for your phrase.
- Python: Try 1 then 0.5. Explain the 0.08 cutoff.

### 8. Better answers

Enter the three values just below, equal to and just above the limit in minutes, separated by commas. Read the JSON and verify the reviewer.

- Reviewer: Why does equality matter? Try the safety check below.
- Python: Inspect the reranked sources and add a boundary test.

### 9. Evaluate five questions

Write five distinct lines, each question | expected ID. Include one question per source, your exact new synonym and one unrelated question with NONE. Use the actual IDs. Aim for at least 4/5.

- Reviewer: Predict the result before running. Explain a mismatch.
- Python: Add an extra test for a misleading match in test_lab.py.

### 10. Human approval

Choose approve, reject or timeout, then | and a reason of five or more words. Preview all outcomes. Save reject or timeout to show a safe stop.

- Reviewer: Explain why the assistant cannot decide alone.
- Python: Check that only explicit approval creates a simulated draft.

## Learning advisor 

- LEARNING-1 For RAG, a prerequisite quiz score of 70 or less calls for guided practice. Above 70, suggest the project lab.
- LEARNING-2 Python basics precede the coding lab.
- LEARNING-3 Embeddings represent text as vectors.

Reviewer path: LEARNING-1 → review → Course mentor

### 1. Your user question

Write a short question in English containing “rag”. Keep amounts out. Your saved question drives the project.

- Reviewer: What is the user trying to decide?
- Python: Inspect tokenize() and identify a removed word.

### 2. Prompt instructions

Write instructions that contain the words “cite” and “ask”. Say what to do when information is missing.

- Reviewer: Try reading your prompt as a customer.
- Python: Inspect how the prompt joins instructions, source and query.

### 3. Document chunks

Enter a chunk size in words from 4 to 20. Look at the splits in LEARNING-1. Try another size if the rule is cut in half.

- Reviewer: Which chunk contains the limit?
- Python: Inspect chunks() and compare 6 with 15 words.

### 4. TF-IDF search

Run Preview. Enter the ID of the highest scoring document for your question. If it is not LEARNING-1, refine your first question.

- Reviewer: Explain which exact word matched.
- Python: Trace the cosine scores in TfidfIndex.scores().

### 5. Cited evidence

Copy an exact phrase of at least three words from LEARNING-1 including the limit 70. Use the source text below.

- Reviewer: Explain why this passage applies.
- Python: Check how the citation is verified against the original.

### 6. Approval graph

Enter the reviewer role shown at the end of the review path.

- Reviewer: Which person should receive an exception?
- Python: Trace the two links in route().

### 7. Hybrid search

Enter a new synonym for “rag”, then a vertical bar and the keyword weight. Example format: new wording | 0.5. Pick a real phrase different from “retrieval augmented generation”. Use a weight from 0 to 1 that finds LEARNING-1.

- Reviewer: Compare keyword and hybrid scores for your phrase.
- Python: Try 1 then 0.5. Explain the 0.08 cutoff.

### 8. Better answers

Enter the three values just below, equal to and just above the limit in points, separated by commas. Read the JSON and verify the reviewer.

- Reviewer: Why does equality matter? Try the safety check below.
- Python: Inspect the reranked sources and add a boundary test.

### 9. Evaluate five questions

Write five distinct lines, each question | expected ID. Include one question per source, your exact new synonym and one unrelated question with NONE. Use the actual IDs. Aim for at least 4/5.

- Reviewer: Predict the result before running. Explain a mismatch.
- Python: Add an extra test for a misleading match in test_lab.py.

### 10. Human approval

Choose approve, reject or timeout, then | and a reason of five or more words. Preview all outcomes. Save reject or timeout to show a safe stop.

- Reviewer: Explain why the assistant cannot decide alone.
- Python: Check that only explicit approval creates a simulated draft.

## Manufacturing / maintenance 

- MANUFACTURING-1 For downtime requests up to 15 minutes, log maintenance request. Above that limit, notify supervisor.
- MANUFACTURING-2 Inventory counts run every Friday.
- MANUFACTURING-3 Training records belong to operations.

Reviewer path: MANUFACTURING-1 → review → Maintenance supervisor

### 1. Your user question

Write a short question in English containing “downtime”. Keep amounts out. Your saved question drives the project.

- Reviewer: What is the user trying to decide?
- Python: Inspect tokenize() and identify a removed word.

### 2. Prompt instructions

Write instructions that contain the words “cite” and “ask”. Say what to do when information is missing.

- Reviewer: Try reading your prompt as a customer.
- Python: Inspect how the prompt joins instructions, source and query.

### 3. Document chunks

Enter a chunk size in words from 4 to 20. Look at the splits in MANUFACTURING-1. Try another size if the rule is cut in half.

- Reviewer: Which chunk contains the limit?
- Python: Inspect chunks() and compare 6 with 15 words.

### 4. TF-IDF search

Run Preview. Enter the ID of the highest scoring document for your question. If it is not MANUFACTURING-1, refine your first question.

- Reviewer: Explain which exact word matched.
- Python: Trace the cosine scores in TfidfIndex.scores().

### 5. Cited evidence

Copy an exact phrase of at least three words from MANUFACTURING-1 including the limit 15. Use the source text below.

- Reviewer: Explain why this passage applies.
- Python: Check how the citation is verified against the original.

### 6. Approval graph

Enter the reviewer role shown at the end of the review path.

- Reviewer: Which person should receive an exception?
- Python: Trace the two links in route().

### 7. Hybrid search

Enter a new synonym for “downtime”, then a vertical bar and the keyword weight. Example format: new wording | 0.5. Pick a real phrase different from “machine offline”. Use a weight from 0 to 1 that finds MANUFACTURING-1.

- Reviewer: Compare keyword and hybrid scores for your phrase.
- Python: Try 1 then 0.5. Explain the 0.08 cutoff.

### 8. Better answers

Enter the three values just below, equal to and just above the limit in minutes, separated by commas. Read the JSON and verify the reviewer.

- Reviewer: Why does equality matter? Try the safety check below.
- Python: Inspect the reranked sources and add a boundary test.

### 9. Evaluate five questions

Write five distinct lines, each question | expected ID. Include one question per source, your exact new synonym and one unrelated question with NONE. Use the actual IDs. Aim for at least 4/5.

- Reviewer: Predict the result before running. Explain a mismatch.
- Python: Add an extra test for a misleading match in test_lab.py.

### 10. Human approval

Choose approve, reject or timeout, then | and a reason of five or more words. Preview all outcomes. Save reject or timeout to show a safe stop.

- Reviewer: Explain why the assistant cannot decide alone.
- Python: Check that only explicit approval creates a simulated draft.

## Customer support 

- RETAIL-1 For unopened items the return window is 7 days from delivery. Later requests need exception review.
- RETAIL-2 Damaged items need photographs for a separate review.
- RETAIL-3 Refunds take five business days after approval.

Reviewer path: RETAIL-1 → review → Returns lead

### 1. Your user question

Write a short question in English containing “return”. Keep amounts out. Your saved question drives the project.

- Reviewer: What is the user trying to decide?
- Python: Inspect tokenize() and identify a removed word.

### 2. Prompt instructions

Write instructions that contain the words “cite” and “ask”. Say what to do when information is missing.

- Reviewer: Try reading your prompt as a customer.
- Python: Inspect how the prompt joins instructions, source and query.

### 3. Document chunks

Enter a chunk size in words from 4 to 20. Look at the splits in RETAIL-1. Try another size if the rule is cut in half.

- Reviewer: Which chunk contains the limit?
- Python: Inspect chunks() and compare 6 with 15 words.

### 4. TF-IDF search

Run Preview. Enter the ID of the highest scoring document for your question. If it is not RETAIL-1, refine your first question.

- Reviewer: Explain which exact word matched.
- Python: Trace the cosine scores in TfidfIndex.scores().

### 5. Cited evidence

Copy an exact phrase of at least three words from RETAIL-1 including the limit 7. Use the source text below.

- Reviewer: Explain why this passage applies.
- Python: Check how the citation is verified against the original.

### 6. Approval graph

Enter the reviewer role shown at the end of the review path.

- Reviewer: Which person should receive an exception?
- Python: Trace the two links in route().

### 7. Hybrid search

Enter a new synonym for “return”, then a vertical bar and the keyword weight. Example format: new wording | 0.5. Pick a real phrase different from “send back”. Use a weight from 0 to 1 that finds RETAIL-1.

- Reviewer: Compare keyword and hybrid scores for your phrase.
- Python: Try 1 then 0.5. Explain the 0.08 cutoff.

### 8. Better answers

Enter the three values just below, equal to and just above the limit in days, separated by commas. Read the JSON and verify the reviewer.

- Reviewer: Why does equality matter? Try the safety check below.
- Python: Inspect the reranked sources and add a boundary test.

### 9. Evaluate five questions

Write five distinct lines, each question | expected ID. Include one question per source, your exact new synonym and one unrelated question with NONE. Use the actual IDs. Aim for at least 4/5.

- Reviewer: Predict the result before running. Explain a mismatch.
- Python: Add an extra test for a misleading match in test_lab.py.

### 10. Human approval

Choose approve, reject or timeout, then | and a reason of five or more words. Preview all outcomes. Save reject or timeout to show a safe stop.

- Reviewer: Explain why the assistant cannot decide alone.
- Python: Check that only explicit approval creates a simulated draft.
