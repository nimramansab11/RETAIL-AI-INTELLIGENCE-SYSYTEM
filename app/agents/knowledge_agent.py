
from app.rag.retrieval import answer_policy_question


class KnowledgeAgent:

    def __init__(self):
        self.name = "Knowledge Agent"

    def run(self, question):

        result = answer_policy_question(question)

        return {
            "agent": self.name,
            "question": question,
            "answer": result["answer"],
            "sources": result["sources"]
        }
