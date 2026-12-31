
import pandas as pd

CATEGORIES = {
    "Delivery": [
        "delivery", "late", "delay", "courier",
        "shipping", "parcel"
    ],
    "Product Defect": [
        "broken", "damaged", "defective",
        "faulty", "not working", "cracked"
    ],
    "Billing": [
        "refund", "payment", "charged",
        "billing", "invoice", "price"
    ],
    "Order Fulfillment": [
        "missing", "wrong item", "incorrect",
        "not received", "incomplete"
    ]
}


def classify_review(text):
    text = str(text).lower()

    for category, keywords in CATEGORIES.items():
        if any(keyword in text for keyword in keywords):
            return category

    positive_words = [
        "excellent", "great", "good",
        "amazing", "satisfied", "love"
    ]

    if any(word in text for word in positive_words):
        return "Positive Feedback"

    return "Other"


def classify_reviews(reviews):
    df = reviews.copy()

    review_column = next(
        (
            col for col in df.columns
            if col in ["review_text", "review", "comment", "text"]
        ),
        None
    )

    if review_column is None:
        raise ValueError(
            f"Review text column not found: {list(df.columns)}"
        )

    df["category"] = df[review_column].apply(classify_review)

    return df


def category_summary(classified):
    return (
        classified.groupby("category")
        .size()
        .reset_index(name="total_reviews")
        .sort_values("total_reviews", ascending=False)
        .reset_index(drop=True)
    )
