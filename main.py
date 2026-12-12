"""Run this file first: python main.py"""

import requests
from api_client import TABLES, fetch_table
from analysis import generate_reports


def main():
    print("AlmaBetter E-Commerce API Project")
    print("Fetching the four datasets...\n")
    dataframes = {}
    try:
        for table in TABLES:
            df = fetch_table(table)
            dataframes[table] = df
            print(f"{table}: {len(df):,} rows; {len(df.columns)} columns")
            print(df.head(3).to_string(index=False), "\n")
    except (requests.RequestException, ValueError) as error:
        print(f"Could not retrieve API data: {error}")
        print("Check your internet connection and whether the company's API is available.")
        return

    try:
        results = generate_reports(
            dataframes["customers"], dataframes["orders"],
            dataframes["order_items"], dataframes["products"]
        )
    except (ValueError, KeyError, Exception) as error:
        # Show what failed, rather than creating a report with inaccurate figures.
        print(f"Analysis could not complete: {error}")
        raise

    print("\nBusiness summary")
    print(f"Total unique orders: {results['total_orders']:,}")
    print(f"Unique purchasing customers: {results['purchasing_customers']:,}")
    print(f"Delivered-order item sales value: {results['delivered_item_value']:,.2f}")
    print("\nReports created in the outputs/ folder.")


if __name__ == "__main__":
    main()
