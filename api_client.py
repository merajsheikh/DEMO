"""Retrieve AlmaBetter e-commerce tables and turn JSON into DataFrames."""

import pandas as pd
import requests

API_URL = "http://4.186.26.27:8787/ecommerce"
TABLES = ("customers", "orders", "order_items", "products")


def fetch_table(table_name: str) -> pd.DataFrame:
    """Fetch one table using the API's 'dataset' query parameter."""
    if table_name not in TABLES:
        raise ValueError(f"Unknown dataset: {table_name}. Choose from {TABLES}.")

    response = requests.get(API_URL, params={"dataset": table_name}, timeout=90)
    response.raise_for_status()
    records = response.json()
    if not isinstance(records, list):
        raise ValueError(f"Expected a JSON list for {table_name}; got {type(records).__name__}.")
    return pd.DataFrame(records)
