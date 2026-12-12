"""Analyze RetailNova transactions and export business reports."""
from pathlib import Path
import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent


def analyze_sales(file_path):
    """Produce the three existing business reports from the sales CSV."""
    df = pd.read_csv(file_path)
    df["Revenue"] = df["Quantity"] * df["Unit_Price"]

    summary = pd.DataFrame({
        "Metric": ["Total Orders", "Total Revenue", "Total Units Sold"],
        "Value": [df["Order_ID"].nunique(), df["Revenue"].sum(), df["Quantity"].sum()],
    })

    category_revenue = (
        df.groupby("Category", as_index=False)["Revenue"]
        .sum()
        .sort_values("Revenue", ascending=False)
    )
    product_revenue = (
        df.groupby("Product", as_index=False)["Revenue"]
        .sum()
        .sort_values("Revenue", ascending=False)
    )

    reports_dir = PROJECT_DIR / "reports"
    reports_dir.mkdir(exist_ok=True)
    summary.to_csv(reports_dir / "sales_summary.csv", index=False)
    category_revenue.to_csv(reports_dir / "category_revenue.csv", index=False)
    product_revenue.to_csv(reports_dir / "product_revenue.csv", index=False)

    print("Sales analysis completed successfully.")
    print("CSV reports generated in the reports folder.")

    # STUDENT EXTENSION TASKS (Section 3.6):
    # 1. Export monthly_revenue.csv with Month (YYYY-MM) and Revenue.
    # 2. Export product_quantity.csv with Product and Quantity, sorted descending.
    # 3. Export high_value_transactions.csv with transactions whose Revenue > 20000.
    # Keep the existing reports working; write new CSVs into reports_dir.
