
from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi import Request
from pydantic import BaseModel
from pathlib import Path

from app.config import (
    APP_TITLE,
    OUTPUT_DIR,
    BASE_DIR
)
from app.data.data_cleaning import clean_all_datasets
from app.agents.manager_agent import ManagerAgent
from app.data.review_classification import classify_reviews

app = FastAPI(
    title=APP_TITLE,
    description="AI-powered Retail Intelligence Dashboard"
)

app.mount(
    "/static",
    StaticFiles(directory=str(BASE_DIR / "static")),
    name="static"
)

templates = Jinja2Templates(
    directory=str(BASE_DIR / "app" / "templates")
)

manager = ManagerAgent()


class ChatRequest(BaseModel):
    question: str


def get_business_data():

    orders, products, reviews = clean_all_datasets()

    result = manager.analyze_business(
        orders,
        products,
        reviews
    )

    classified = classify_reviews(reviews)

    classified.to_csv(
        OUTPUT_DIR / "classified_reviews.csv",
        index=False
    )

    return result



@app.get("/", response_class=HTMLResponse)
def home(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="index.html"
    )



@app.get("/api/dashboard")
def dashboard():

    try:
        result = get_business_data()

        return result

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )


@app.post("/api/chat")
def chat(request: ChatRequest):

    try:
        result = manager.answer_question(
            request.question
        )

        return result

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )


@app.get("/api/health")
def health():

    return {
        "status": "healthy",
        "application": APP_TITLE
    }
