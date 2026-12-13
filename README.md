# AI Tech Consultant

## Project Overview

AI Tech Consultant is a Python-based project designed to help manage customer support knowledge, email responses, and project scope preparation.

The project contains three connected modules:

### Task 1: Knowledge Brain
- Collects support articles from the Brilliant Directories Solution Center.
- Stores article information in JSON format.
- Searches articles based on customer questions.
- Provides answers with source links.
- Escalates questions when relevant information is unavailable.
- Stores expert feedback.

### Task 2: Inbox Agent
- Accepts customer emails.
- Connects to the Knowledge Brain to find relevant answers.
- Generates draft email replies.
- Allows human review and approval.
- Stores email review records.

### Task 3: Meeting to Scope of Work
- Accepts meeting transcripts.
- Extracts project requirements.
- Generates tasks and estimated hours.
- Creates a project proposal.
- Identifies new requests in follow-up meetings.
- Records human approval of project scopes.

## Technologies Used

- Python
- FastAPI
- Requests
- BeautifulSoup
- Pydantic
- JSON
- Uvicorn

## How to Run

Install dependencies:

```bash
pip install -r requirements.txt
```

Start each application in a separate terminal:

```bash
python -m uvicorn task1_knowledge_brain.main:app --reload --port 8000
```

```bash
python -m uvicorn task2_inbox_agent.main:app --reload --port 8001
```

```bash
python -m uvicorn task3_meeting_scope.main:app --reload --port 8002
```

API documentation:

- Task 1: http://127.0.0.1:8000/docs
- Task 2: http://127.0.0.1:8001/docs
- Task 3: http://127.0.0.1:8002/docs

## Project Status

This project is a working prototype. Some features use basic keyword matching and rule-based processing. Advanced AI integration, automated learning, and full-scale data ingestion are not yet implemented.