
from app.agents.data_analyst_agent import DataAnalystAgent
from app.agents.classification_agent import ClassificationAgent
from app.agents.knowledge_agent import KnowledgeAgent
from app.agents.recommendation_agent import RecommendationAgent


class ManagerAgent:

    def __init__(self):
        self.data_agent = DataAnalystAgent()
        self.classification_agent = ClassificationAgent()
        self.knowledge_agent = KnowledgeAgent()
        self.recommendation_agent = RecommendationAgent()

    def analyze_business(self, orders, products, reviews):

        sales = self.data_agent.run(orders, products)

        classification = self.classification_agent.run(reviews)

        recommendations = self.recommendation_agent.run(
            sales["sales_summary"],
            classification["summary"]
        )

        return {
            "sales": sales,
            "classification": {
                "summary": classification["summary"].to_dict(
                    orient="records"
                )
            },
            "recommendations": recommendations
        }

    def answer_question(self, question):
        return self.knowledge_agent.run(question)
