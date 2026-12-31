
import os

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel

from app.config import APP_TITLE, OUTPUT_DIR, BASE_DIR
from app.data.data_cleaning import clean_all_datasets
from app.agents.manager_agent import ManagerAgent
from app.data.review_classification import classify_reviews


app = FastAPI(
    title=APP_TITLE,
    description="AI-powered Retail Intelligence Dashboard"
)


# Static files
app.mount(
    "/static",
    StaticFiles(directory=str(BASE_DIR / "static")),
    name="static"
)


# HTML templates
templates = Jinja2Templates(
    directory=str(BASE_DIR / "app" / "templates")
)


# Initialize manager agent
manager = ManagerAgent()


# Chat request model
class ChatRequest(BaseModel):
    question: str


# Business data processing
def get_business_data():

    orders, products, reviews = clean_all_datasets()

    result = manager.analyze_business(
        orders,
        products,
        reviews
    )

    classified = classify_reviews(reviews)

    # Save output only during local development
    if os.getenv("VERCEL") != "1":
        classified.to_csv(
            OUTPUT_DIR / "classified_reviews.csv",
            index=False
        )

    return result


# Home page
@app.get("/", response_class=HTMLResponse)
def home(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="index.html"
    )


# Dashboard API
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


# AI Policy Assistant API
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


# Health check API
@app.get("/api/health")
def health():

    return {
        "status": "healthy",
        "application": APP_TITLE
    }
