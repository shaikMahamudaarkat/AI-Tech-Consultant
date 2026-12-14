# AI Tech Consultant

## Project Overview

AI Tech Consultant is a Python-based prototype designed to support customer service operations through three connected modules: knowledge retrieval, email draft generation, and meeting-to-project-scope preparation.

## Project Modules

### Task 1: Knowledge Brain
- Collects support articles from the Brilliant Directories Solution Center.
- Stores article information in JSON format.
- Searches articles using keyword matching.
- Provides answers with source links.
- Escalates unsupported questions for human review.
- Stores expert feedback.

### Task 2: Inbox Agent
- Accepts customer emails.
- Connects to the Knowledge Brain to retrieve relevant information.
- Generates draft email replies.
- Supports human review and approval.
- Stores email review records.

### Task 3: Meeting to Scope of Work
- Accepts meeting transcripts.
- Extracts basic project requirements.
- Generates project tasks and estimated hours.
- Creates a project proposal.
- Identifies potentially out-of-scope requests in follow-up meetings.
- Records human approval decisions.

## Technologies Used

- Python
- FastAPI
- Requests
- BeautifulSoup
- Pydantic
- JSON
- Uvicorn

## Project Structure

- `task1_knowledge_brain/` – Knowledge Brain module
- `task2_inbox_agent/` – Inbox Agent module
- `task3_meeting_scope/` – Meeting-to-Scope module

## How to Run

Install dependencies:

```bash
pip install -r requirements.txt
```

Run each application in a separate terminal:

**Task 1:**
```bash
python -m uvicorn task1_knowledge_brain.main:app --reload --port 8000
```

**Task 2:**
```bash
python -m uvicorn task2_inbox_agent.main:app --reload --port 8001
```

**Task 3:**
```bash
python -m uvicorn task3_meeting_scope.main:app --reload --port 8002
```

## API Documentation

- Task 1: http://127.0.0.1:8000/docs
- Task 2: http://127.0.0.1:8001/docs
- Task 3: http://127.0.0.1:8002/docs

## Current Status and Limitations

This project is a working prototype. The Knowledge Brain currently contains 10 sample articles and uses basic keyword matching. Email replies use predefined templates, and project estimates use simple rule-based logic.

Full-scale website ingestion, advanced AI integration, automated learning, and production-level workflows are not yet implemented.

Human review is required for important decisions and unsupported questions.

