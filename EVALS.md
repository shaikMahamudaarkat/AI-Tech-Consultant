# EVALUATION REPORT – AI Tech Consultant

## 1. Testing Overview

The three modules were tested manually using their FastAPI Swagger documentation.

The tests focused on API functionality, module communication, data storage, error handling, and human approval.

## 2. Task 1 – Knowledge Brain

| Test | Expected Result | Actual Result |
|---|---|---|
| Open API home endpoint | API responds successfully | Passed |
| Retrieve stored articles | Article list is returned | Passed |
| Search for mass email campaign | Matching article is found | Passed |
| Search for website development | No irrelevant article is returned | Passed |
| Ask an unsupported question | Human review is requested | Passed |
| View escalations | Pending questions are displayed | Passed |
| Submit expert feedback | Feedback is saved | Passed |

**Observations:**
- The application successfully retrieves stored articles.
- Keyword matching returns relevant results for supported queries.
- Unsupported questions trigger human escalation.
- Expert feedback is stored in a JSON file.

## 3. Task 2 – Inbox Agent

| Test | Expected Result | Actual Result |
|---|---|---|
| Open API home endpoint | API responds successfully | Passed |
| Process customer email | Email is accepted | Passed |
| Connect to Knowledge Brain | Knowledge answer is retrieved | Passed |
| Generate draft reply | Draft email is returned | Passed |
| Include article source | Source information is included | Passed |
| Submit human email review | Review is saved | Passed |

**Observations:**
- The Inbox Agent successfully communicates with the Knowledge Brain.
- Draft replies include greetings, support answers, and closing messages.
- Human approval records are stored in `email_reviews.json`.

## 4. Task 3 – Meeting to Scope of Work

| Test | Expected Result | Actual Result |
|---|---|---|
| Generate project scope | Requirements are extracted | Passed |
| Generate project tasks | Tasks are created | Passed |
| Estimate project hours | Hours are calculated | Passed |
| Generate proposal | Proposal is returned | Passed |
| Search existing knowledge | Knowledge Brain results are retrieved | Passed |
| Filter weak article matches | Weak matches are excluded using a score threshold | Passed |
| Detect follow-up requests | New requests are identified | Passed |
| Record scope approval | Approval is saved | Passed |
| Test Knowledge Brain unavailable | Clear failure message is returned | Passed |

**Observations:**
- The module successfully generates a basic project scope and proposal.
- Follow-up requests can be identified and flagged