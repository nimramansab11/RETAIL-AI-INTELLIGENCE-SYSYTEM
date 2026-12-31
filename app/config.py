
from pathlib import Path
import os
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent

IS_VERCEL = os.getenv("VERCEL") == "1"

load_dotenv(BASE_DIR / ".env")

DATA_DIR = BASE_DIR / "datasets"
DOCUMENTS_DIR = BASE_DIR / "documents"
OUTPUT_DIR = BASE_DIR / "outputs"
VISUALIZATION_DIR = OUTPUT_DIR / "visualizations"
CHROMA_DIR = BASE_DIR / "chroma_db"

ORDERS_FILE = DATA_DIR / "orders.csv"
PRODUCTS_FILE = DATA_DIR / "products.csv"
REVIEWS_FILE = DATA_DIR / "reviews.csv"

EMBEDDING_MODEL = "all-MiniLM-L6-v2"
COLLECTION_NAME = "retail_policy_documents"

APP_TITLE = "Retail Intelligence AI"
APP_DESCRIPTION = (
    "AI-powered retail analytics, customer review classification "
    "and policy question answering system."
)

if not IS_VERCEL:
    for folder in [OUTPUT_DIR, VISUALIZATION_DIR, CHROMA_DIR]:
        folder.mkdir(parents=True, exist_ok=True)
