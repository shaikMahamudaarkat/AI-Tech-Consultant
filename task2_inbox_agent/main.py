print("UPDATED TASK 2 CODE IS RUNNING")

from fastapi import FastAPI
from pydantic import BaseModel
import requests
import json
from pathlib import Path

app = FastAPI(title="AI Tech Consultant - Inbox Agent")
REVIEWS_FILE = Path(__file__).parent / "email_reviews.json"
print("REGISTERING UPDATED PROCESS EMAIL ROUTE")


class CustomerEmail(BaseModel):
    sender: str
    subject: str
    body: str


class EmailReview(BaseModel):
    sender: str
    subject: str
    draft_reply: str
    approved: bool
    edited_reply: str = ""


@app.get("/")
def home():
    return {
        "message": "Welcome to AI Tech Consultant - Inbox Agent",
        "status": "Inbox Agent API is running"
    }


@app.post("/process-email")
def process_email(email: CustomerEmail):
    try:
        response = requests.get(
            "https://ai-tech-consultant-knowledge-brain.onrender.com/ask",
            params={"q": email.body},
            timeout=10
        )

        response.raise_for_status()
        knowledge = response.json()

        return {
            "sender": email.sender,
            "subject": "Re: " + email.subject,
            "customer_question": email.body,
            "draft_reply": (
                "Hello,\n\n"
                "Thank you for contacting our support team.\n\n"
                + knowledge["answer"]
                + "\n\nPlease let us know if you need any further assistance.\n\n"
                "Best regards,\n"
                "Customer Support Team"
            ),
            "sources": knowledge["sources"],
            "needs_human": knowledge["needs_human"],
            "approval_status": "pending_review",
            "status": "draft_ready"
        }

    except requests.RequestException as error:
        return {
            "message": "Knowledge Brain is currently unavailable.",
            "error": str(error),
            "status": "failed"
        }

@app.post("/review-email")
def review_email(review: EmailReview):

    reviews = []

    if REVIEWS_FILE.exists():
        with open(REVIEWS_FILE, "r", encoding="utf-8") as file:
            reviews = json.load(file)

    review_record = {
        "sender": review.sender,
        "subject": review.subject,
        "original_draft": review.draft_reply,
        "approved": review.approved,
        "final_reply": review.edited_reply if review.edited_reply else review.draft_reply
    }

    reviews.append(review_record)

    with open(REVIEWS_FILE, "w", encoding="utf-8") as file:
        json.dump(reviews, file, indent=4)

    return {
        "message": "Email review saved successfully",
        "approved": review.approved,
        "total_reviews": len(reviews)
    }