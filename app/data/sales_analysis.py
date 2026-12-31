
import pandas as pd


def prepare_sales_data(orders, products):
    data = orders.merge(
        products,
        on="product_id",
        how="left"
    )

    data["gross_revenue"] = (
        data["units"] * data["price_pkr"]
    )

    data["discount_amount"] = (
        data["gross_revenue"] *
        data["discount_pct"] / 100
    )

    data["net_revenue"] = (
        data["gross_revenue"] -
        data["discount_amount"]
    )

    return data


def calculate_sales_summary(orders, products):
    data = prepare_sales_data(orders, products)

    if "status" in data.columns:
        completed = data[
            data["status"].astype(str).str.lower()
            == "completed"
        ].copy()
    else:
        completed = data.copy()

    return {
        "total_orders": int(len(data)),
        "completed_orders": int(len(completed)),
        "total_revenue": round(
            completed["net_revenue"].sum(), 2
        ),
        "total_units": int(completed["units"].sum()),
        "total_discounts": round(
            completed["discount_amount"].sum(), 2
        )
    }


def top_products(orders, products, limit=5):
    data = prepare_sales_data(orders, products)

    result = (
        data.groupby("product_name")
        .agg(
            units_sold=("units", "sum"),
            revenue=("net_revenue", "sum")
        )
        .sort_values("revenue", ascending=False)
        .head(limit)
        .reset_index()
    )

    return result


def monthly_sales(orders, products):
    data = prepare_sales_data(orders, products)

    data["month"] = pd.to_datetime(
        data["order_date"], errors="coerce"
    ).dt.to_period("M").astype(str)

    if "status" in data.columns:
        data = data[
            data["status"].astype(str).str.lower()
            == "completed"
        ]

    return (
        data.groupby("month")["net_revenue"]
        .sum()
        .reset_index()
    )
