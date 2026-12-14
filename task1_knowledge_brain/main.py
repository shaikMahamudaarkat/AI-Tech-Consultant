
import json
import re
from pathlib import Path
from datetime import datetime
from fastapi import FastAPI, Query
from pydantic import BaseModel

app = FastAPI(title="AI Tech Consultant - Knowledge Brain")


class ExpertFeedback(BaseModel):
    question: str
    expert_answer: str

ARTICLES_FILE = Path(__file__).parent / "articles.json"
ESCALATIONS_FILE = Path(__file__).parent / "escalations.json"
FEEDBACK_FILE = Path(__file__).parent / "expert_feedback.json"

def load_articles():
    if not ARTICLES_FILE.exists():
        return []

    with open(ARTICLES_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def save_escalation(question: str):
    if ESCALATIONS_FILE.exists():
        with open(ESCALATIONS_FILE, "r", encoding="utf-8") as file:
            escalations = json.load(file)
    else:
        escalations = []

    escalations.append({
        "question": question,
        "created_at": datetime.now().isoformat(),
        "status": "pending"
    })

    with open(ESCALATIONS_FILE, "w", encoding="utf-8") as file:
        json.dump(escalations, file, indent=4, ensure_ascii=False)

def search_articles(question: str, articles: list):
    """Find articles that best match the user's question."""

    words = set(re.findall(r"\b[a-zA-Z0-9]+\b", question.lower()))

    stop_words = {
        "the", "is", "a", "an", "how", "do", "i",
        "can", "to", "of", "for", "what", "we",
        "need", "with", "and", "our"
    }

    words = words - stop_words

    results = []

    for article in articles:
        title = article.get("title", "").lower()
        content = article.get("content", "").lower()

        title_score = sum(1 for word in words if word in title)
        content_score = sum(1 for word in words if word in content)

        score = (title_score * 3) + content_score

        if title_score >= 2:
            results.append({
                "title": article["title"],
                "url": article["url"],
                "content": article["content"],
                "score": score
            })

    results.sort(key=lambda item: item["score"], reverse=True)

    return results


@app.get("/")
def home():
    return {
        "message": "Welcome to AI Tech Consultant!",
        "status": "Knowledge Brain API is running"
    }


@app.get("/articles")
def get_articles():
    articles = load_articles()

    return {
        "total_articles": len(articles),
        "articles": [
            {"title": a["title"], "url": a["url"]}
            for a in articles
        ]
    }


@app.get("/search")
def search(q: str = Query(..., min_length=2)):
    articles = load_articles()
    results = search_articles(q, articles)

    if not results:
        return {
            "message": "I could not find a relevant article. Please contact a human support expert.",
            "results": []
        }

    return {
        "question": q,
        "results": results[:3]
    }


@app.get("/ask")
def ask_question(q: str = Query(..., min_length=2)):
    articles = load_articles()
    results = search_articles(q, articles)

    if not results or results[0]["score"] < 2:
        save_escalation(q)

        return {
            "question": q,
            "answer": "I don't have enough information to answer this question confidently. Please contact a human support expert.",
            "sources": [],
            "needs_human": True
        }

    best_article = results[0]

    return {
        "question": q,
        "answer": best_article["content"],
        "sources": [
            {
                "title": best_article["title"],
                "url": best_article["url"]
            }
        ],
        "needs_human": False
    }
@app.get("/escalations")
def get_escalations():
    if not ESCALATIONS_FILE.exists():
        return {
            "total_escalations": 0,
            "escalations": []
        }

    with open(ESCALATIONS_FILE, "r", encoding="utf-8") as file:
        escalations = json.load(file)

    return {
        "total_escalations": len(escalations),
        "escalations": escalations
    }

@app.post("/expert-feedback")
def add_expert_feedback(feedback: ExpertFeedback):
    if FEEDBACK_FILE.exists():
        with open(FEEDBACK_FILE, "r", encoding="utf-8") as file:
            feedback_list = json.load(file)
    else:
        feedback_list = []

    feedback_list.append({
        "question": feedback.question,
        "expert_answer": feedback.expert_answer,
        "created_at": datetime.now().isoformat()
    })

    with open(FEEDBACK_FILE, "w", encoding="utf-8") as file:
        json.dump(feedback_list, file, indent=4, ensure_ascii=False)

    return {
        "message": "Expert feedback saved successfully",
        "question": feedback.question
    }
