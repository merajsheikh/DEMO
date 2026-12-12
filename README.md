# AlmaBetter E-Commerce API — VS Code Starter Project

This is the same **customer → order → order items → product** workflow introduced in the Google Colab API lesson, organized as a simple Python project.

## Download and open

1. Extract the downloaded ZIP file.
2. Open **VS Code → File → Open Folder** and choose `AlmaBetter_Ecommerce_API_VSCode`.
3. Install VS Code's **Python** extension from Microsoft.
4. Install Python 3 if needed: https://www.python.org/downloads/
5. Open **Terminal → New Terminal** in VS Code.

## Create a virtual environment

Windows (PowerShell):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Windows (Command Prompt):

```cmd
py -m venv .venv
.venv\Scripts\activate.bat
```

macOS / Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

In VS Code select **Python: Select Interpreter** and choose the interpreter inside `.venv`.

## Install the libraries

```bash
python -m pip install -r requirements.txt
```

`requirements.txt` lists the libraries used by the project: **requests** and **pandas**.

## Run the program

```bash
python main.py
```

The first request may take a little time because the API returns full tables. The application prints the first three rows of each table and then writes its reports to `outputs/`.

## What is inside?

- `main.py` — Run this file first. Fetches the four datasets and prints summaries.
- `api_client.py` — Defines the live API URL and fetches JSON using the `dataset` parameter.
- `analysis.py` — Combines the DataFrames and calculates basic metrics.
- `requirements.txt` — Required Python packages.
- `outputs/` — Folder for the generated CSV reports and `analysis_report.md`.
- `tests/test_analysis.py` — Small automated test using **invented test records only**; does not call the API.

## API details

Discovery: `http://4.186.26.27:8787/ecommerce_tables`

Data endpoint: `http://4.186.26.27:8787/ecommerce?dataset=customers`

Change `customers` to `orders`, `order_items` or `products`. The live API must be reachable; if it is offline or blocked, the program cannot fetch data. This ZIP **does not include real customer data**.

## What do the outputs mean?

- `order_status_summary.csv` — Number of orders per status.
- `orders_by_customer_state.csv` — Distinct orders for each customer state.
- `product_category_sales.csv` — Delivered-order item price totals by product category.
- `analysis_report.md` — Readable summary based on the current API data.

**Sales definition:** The program sums `order_items.price` for delivered orders. This is an item-price total, *not* payment revenue or profit and it does not include freight.

## If something goes wrong

- **No module named pandas/requests:** activate `.venv` and install requirements again.
- **python not recognized:** install Python, or on Windows try `py` to create the environment.
- **API connection refused / timed out:** verify the internet connection and check whether the company API is running and accessible.
- **Missing expected columns:** the live API schema may have changed; review the returned DataFrame columns.

## Instructor note

The project's endpoint and field names are based on the shared instructor reference notebook. The API could not be reached from the packaging environment, so the full live-data flow should be run once on the instructor's computer before distributing the lesson.
