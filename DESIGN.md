# DESIGN DOCUMENT – AI Tech Consultant

## 1. System Overview

AI Tech Consultant is a Python-based application consisting of three modules:

1. Knowledge Brain
2. Inbox Agent
3. Meeting to Scope of Work

Each module is developed using FastAPI and exposes REST API endpoints. The modules communicate with each other through HTTP requests.

## 2. System Architecture

The application follows a modular architecture.

### Module 1: Knowledge Brain

**Purpose:** To store and retrieve customer support knowledge.

**Implementation:**
- Uses a web scraper to collect articles from the Brilliant Directories Solution Center.
- Uses BeautifulSoup to extract article titles and content.
- Stores collected articles in a JSON file.
- Uses keyword-based matching to search for relevant articles.
- Returns answers with article titles and source URLs.
- Creates escalation records when a question cannot be answered confidently.
- Stores expert feedback separately.

**Main API endpoints:**
- GET `/articles`
- GET `/search`
- GET `/ask`
- GET `/escalations`
- POST `/expert-feedback`

**Data storage:**
- `articles.json`
- `escalations.json`
- `expert_feedback.json`

### Module 2: Inbox Agent

**Purpose:** To help customer support teams prepare email responses.

**Implementation:**
- Accepts customer email details such as sender, subject, and body.
- Sends the customer question to the Knowledge Brain API.
- Receives the answer and available source links.
- Creates a draft email using a predefined response template.
- Marks the draft for human review.
- Stores human approval and edited responses.

**Main API endpoints:**
- POST `/process-email`
- POST `/review-email`

**Data storage:**
- `email_reviews.json`

### Module 3: Meeting to Scope of Work

**Purpose:** To convert meeting discussions into structured project scopes.

**Implementation:**
- Accepts client details, project name, and meeting transcript.
- Extracts requirements by splitting the transcript into sentences.
- Creates tasks from the extracted requirements.
- Assigns an estimated two hours to each task.
- Generates a basic project proposal.
- Connects to the Knowledge Brain to search existing knowledge.
- Compares follow-up meeting requests with the original scope.
- Records human approval of project scopes.

**Main API endpoints:**
- POST `/generate-scope`
- POST `/compare-followup`
- POST `/approve-scope`

**Data storage:**
- `approvals.json`

## 3. Module Communication

### Knowledge Brain and Inbox Agent

The Inbox Agent sends customer questions to the Knowledge Brain using an HTTP GET request.

The Knowledge Brain searches its stored articles and returns an answer, source links, and a human-review indicator.

The Inbox Agent uses this information to prepare a draft response.

### Knowledge Brain and Meeting Module

The Meeting module sends meeting transcript information to the Knowledge Brain search API.

Relevant search results are filtered using a keyword score threshold.

If the Knowledge Brain is unavailable, the Meeting module continues generating the project scope and proposal while displaying a human-review warning.

### Architecture Flow

Customer Email → Inbox Agent → Knowledge Brain → Draft Email → Human Review

Meeting Transcript → Meeting Module → Knowledge Brain → Requirements → Tasks → Proposal → Human Approval

## 4. Error Handling and Human Review

Human involvement is included in important stages.

- Unanswered customer questions are added to the escalation records.
- Email drafts require human review.
- Project scope approval is required before acceptance.
- New requests identified in follow-up meetings are flagged for review.
- If the Knowledge Brain API is unavailable, the Meeting module reports the failure and continues processing the transcript.

## 5. Technology Choices

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| FastAPI | Building REST APIs |
| Uvicorn | Running API servers |
| Requests | Communication between modules |
| BeautifulSoup | Extracting web page content |
| Pydantic | Validating API input |
| JSON | Storing application data |

Separate API ports are used:

- Knowledge Brain: 8000
- Inbox Agent: 8001
- Meeting Module: 8002

## 6. Current Limitations and Future Improvements

The current implementation is a functional prototype.

The following improvements are planned:

1. Expand article collection beyond the current 10 sample articles.
2. Add resumable scraping and automatic sitemap synchronization.
3. Implement semantic search and AI-generated answers.
4. Add image understanding for support articles.
5. Implement learning from human-edited email replies.
6. Add realistic project-hour estimation instead of fixed estimates.
7. Improve follow-up meeting comparison to identify individual out-of-scope requirements.
8. Add comprehensive evaluation cases and AI model comparisons.
9. Explore advanced AI and multi-agent workflows.

## 7. Conclusion

The AI Tech Consultant prototype demonstrates how three independent modules can work together through REST APIs to support knowledge retrieval, customer email drafting, and project scope preparation.

The current implementation focuses on basic functionality, modular design, data storage, error handling, and human approval. Further development is required to achieve the complete advanced AI workflows described in the project requirements.