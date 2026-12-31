
class RecommendationAgent:

    def __init__(self):
        self.name = "Recommendation Agent"

    def run(self, sales_summary, review_summary):

        recommendations = []

        revenue = sales_summary.get("total_revenue", 0)

        if revenue > 0:
            recommendations.append(
                "Monitor monthly revenue trends to identify growth opportunities."
            )

        if not review_summary.empty:

            categories = review_summary.set_index(
                "category"
            )["total_reviews"].to_dict()

            delivery = categories.get("Delivery", 0)
            defects = categories.get("Product Defect", 0)
            billing = categories.get("Billing", 0)
            fulfillment = categories.get("Order Fulfillment", 0)

            if delivery > 0:
                recommendations.append(
                    "Review delivery delays and coordinate with courier teams."
                )

            if defects > 0:
                recommendations.append(
                    "Investigate product defects and monitor warranty claims."
                )

            if billing > 0:
                recommendations.append(
                    "Review billing complaints and payment processes."
                )

            if fulfillment > 0:
                recommendations.append(
                    "Improve order packing and product verification."
                )

        if not recommendations:
            recommendations.append(
                "Continue monitoring sales and customer feedback."
            )

        return {
            "agent": self.name,
            "recommendations": recommendations
        }
