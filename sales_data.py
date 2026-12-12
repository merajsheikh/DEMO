"""Create the RetailNova sample sales dataset as a CSV file."""
from pathlib import Path
import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent


def generate_sales_data():
    """Generate sample transactions and return the CSV path."""
    sales = [
        [101, "2026-01-05", "Laptop", "Electronics", 2, 45000],
        [102, "2026-01-08", "Mouse", "Accessories", 5, 800],
        [103, "2026-01-12", "Keyboard", "Accessories", 3, 1500],
        [104, "2026-02-03", "Monitor", "Electronics", 2, 12000],
        [105, "2026-02-10", "Headphones", "Accessories", 4, 3000],
        [106, "2026-02-15", "Laptop", "Electronics", 1, 45000],
        [107, "2026-03-04", "Mouse", "Accessories", 6, 800],
        [108, "2026-03-11", "Monitor", "Electronics", 3, 12000],
        [109, "2026-03-16", "Keyboard", "Accessories", 4, 1500],
        [110, "2026-03-22", "Headphones", "Accessories", 2, 3000],
    ]
    columns = ["Order_ID", "Order_Date", "Product", "Category", "Quantity", "Unit_Price"]
    df = pd.DataFrame(sales, columns=columns)
    data_dir = PROJECT_DIR / "data"
    data_dir.mkdir(exist_ok=True)
    file_path = data_dir / "sales_data.csv"
    df.to_csv(file_path, index=False)
    print("Sales dataset generated successfully.")
    return file_path
