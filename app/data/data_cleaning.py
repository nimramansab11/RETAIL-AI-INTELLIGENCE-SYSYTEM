
import pandas as pd
from app.config import ORDERS_FILE, PRODUCTS_FILE, REVIEWS_FILE


def load_datasets():
    orders = pd.read_csv(ORDERS_FILE)
    products = pd.read_csv(PRODUCTS_FILE)
    reviews = pd.read_csv(REVIEWS_FILE)

    return orders, products, reviews


def clean_orders(df):
    df = df.copy()

    df.columns = df.columns.str.strip().str.lower()

    df = df.drop_duplicates()

    if "order_date" in df.columns:
        df["order_date"] = pd.to_datetime(
            df["order_date"], errors="coerce"
        )

    numeric_columns = ["units", "discount_pct"]

    for column in numeric_columns:
        if column in df.columns:
            df[column] = pd.to_numeric(
                df[column], errors="coerce"
            )

    if "units" in df.columns:
        df["units"] = df["units"].fillna(0)

    if "discount_pct" in df.columns:
        df["discount_pct"] = df["discount_pct"].fillna(0)

    return df


def clean_products(df):
    df = df.copy()
    df.columns = df.columns.str.strip().str.lower()
    df = df.drop_duplicates(subset=["product_id"])

    if "price_pkr" in df.columns:
        df["price_pkr"] = pd.to_numeric(
            df["price_pkr"], errors="coerce"
        )

    return df


def clean_reviews(df):
    df = df.copy()
    df.columns = df.columns.str.strip().str.lower()
    df = df.drop_duplicates()

    return df


def clean_all_datasets():
    orders, products, reviews = load_datasets()

    orders = clean_orders(orders)
    products = clean_products(products)
    reviews = clean_reviews(reviews)

    return orders, products, reviews
