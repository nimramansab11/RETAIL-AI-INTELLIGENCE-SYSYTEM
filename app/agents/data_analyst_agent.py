
from app.data.sales_analysis import (
    calculate_sales_summary,
    top_products,
    monthly_sales
)


class DataAnalystAgent:

    def __init__(self):
        self.name = "Data Analyst Agent"

    def run(self, orders, products):

        summary = calculate_sales_summary(orders, products)
        products_data = top_products(orders, products)
        monthly_data = monthly_sales(orders, products)

        return {
            "agent": self.name,
            "sales_summary": summary,
            "top_products": products_data.to_dict(orient="records"),
            "monthly_sales": monthly_data.to_dict(orient="records")
        }
