import requests
import json
from pathlib import Path
from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional

app = FastAPI(title="AI Tech Consultant - Meeting to Scope of Work")
APPROVALS_FILE = Path(__file__).parent / "approvals.json"
def search_knowledge_brain(query: str):
    try:
        response = requests.get(
            "https://ai-tech-consultant-knowledge-brain.onrender.com/search",
            params={"q": query},
            timeout=10
        )

        response.raise_for_status()
        return response.json()

    except requests.RequestException as error:
        return {
            "error": str(error),
            "results": []
        }

class MeetingTranscript(BaseModel):
    client_name: str
    project_name: str
    transcript: str


class FollowUpMeeting(BaseModel):
    project_name: str
    original_scope: list[str]
    followup_transcript: str


class ScopeApproval(BaseModel):
    project_name: str
    approved: bool
    comments: Optional[str] = ""


@app.get("/")
def home():
    return {
        "message": "Meeting to Scope of Work API is running"
    }

@app.post("/generate-scope")
def generate_scope(meeting: MeetingTranscript):

    transcript = meeting.transcript
    knowledge = search_knowledge_brain(transcript)
    relevant_articles = [
        article for article in knowledge.get("results", [])
        if article.get("score", 0) >= 10
    ] 

    # Extract requirements from the meeting
    sentences = transcript.replace("\n", ".").split(".")

    requirements = [
        sentence.strip()
        for sentence in sentences
        if len(sentence.strip()) > 10
    ]

    # Create tasks from the requirements
    tasks = []

    for index, requirement in enumerate(requirements, start=1):
        tasks.append({
            "task_id": index,
            "task": requirement,
            "estimated_hours": 2
        })

    total_hours = len(tasks) * 2

    # Generate a project proposal
    proposal = (
        f"Project Proposal for {meeting.project_name}\n\n"
        f"Client: {meeting.client_name}\n\n"
        f"Project Scope:\n"
        + "\n".join(f"- {item}" for item in requirements)
        + f"\n\nEstimated Effort: {total_hours} hours"
    )

    return {
        "existing_knowledge": {
            "results": relevant_articles,
            "relevant_count": len(relevant_articles),
            "message": (
               "Knowledge Brain is unavailable. Human review required."
                if knowledge.get("error")
                else "Existing knowledge found. Please review the articles."
                if relevant_articles
                else "No relevant existing knowledge found. Human review required."
            )
        },
        "client_name": meeting.client_name,
        "project_name": meeting.project_name,
        "project_scope": requirements,
        "tasks": tasks,
        "total_estimated_hours": total_hours,
        "proposal": proposal,
        "approval_required": True
    }

@app.post("/compare-followup")
def compare_followup(meeting: FollowUpMeeting):

    original_scope = [
        item.lower().strip()
        for item in meeting.original_scope
    ]

    sentences = meeting.followup_transcript.replace("\n", ".").split(".")

    new_requests = []

    for sentence in sentences:
        request = sentence.strip()

        if len(request) < 5:
            continue

        request_lower = request.lower()

        if not any(
            request_lower in item or item in request_lower
            for item in original_scope
        ):
            new_requests.append(request)

    return {
        "project_name": meeting.project_name,
        "original_scope": meeting.original_scope,
        "new_requests": new_requests,
        "out_of_scope_count": len(new_requests),
        "message": "Please review new requests before accepting them."
    }

@app.post("/approve-scope")
def approve_scope(approval: ScopeApproval):

    approvals = []

    if APPROVALS_FILE.exists():
        with open(APPROVALS_FILE, "r", encoding="utf-8") as file:
            approvals = json.load(file)

    approval_record = {
        "project_name": approval.project_name,
        "approved": approval.approved,
        "comments": approval.comments
    }

    approvals.append(approval_record)

    with open(APPROVALS_FILE, "w", encoding="utf-8") as file:
        json.dump(approvals, file, indent=4)

    return {
        "message": "Scope approval recorded successfully",
        "project_name": approval.project_name,
        "approved": approval.approved,
        "total_approvals": len(approvals)
    }