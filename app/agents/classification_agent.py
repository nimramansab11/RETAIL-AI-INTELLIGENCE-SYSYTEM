
from app.data.review_classification import classify_reviews, category_summary


class ClassificationAgent:

    def __init__(self):
        self.name = "Classification Agent"

    def run(self, reviews):

        classified = classify_reviews(reviews)
        summary = category_summary(classified)

        return {
            "agent": self.name,
            "classified_reviews": classified,
            "summary": summary
        }
