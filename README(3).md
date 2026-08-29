# Data Cleaning & Reporting Automation

## Project Objective
Automate data preprocessing, cleaning, reporting, and visual summaries using Python and pandas.

## Key Features
- Removes duplicate records
- Handles missing Sales and Order_Date values
- Standardizes text and status values
- Converts dates and numeric fields to correct data types
- Creates category, city, status, and monthly summaries
- Generates charts automatically
- Exports cleaned data and an Excel report

## Files
- `raw_data.csv` — intentionally messy sample input data
- `automation.py` — reusable automation script
- `output/cleaned_data.csv` — cleaned dataset
- `output/automated_report.xlsx` — Excel report
- `output/charts/` — generated visual summaries

## How to Run
1. Install dependencies:
   `pip install pandas openpyxl matplotlib`
2. Put the input file in the project folder as `raw_data.csv`.
3. Run:
   `python automation.py`
4. Open `output/automated_report.xlsx`.

## Sample Results
- Initial rows: 26
- Final rows: 25
- Duplicates removed: 1
- Missing Sales filled: 1
- Missing dates filled: 1
- Total sales: 157,100.00
- Average order value: 6,284.00

## Expected Outcome
The project demonstrates data preprocessing, automation, and reporting efficiency using Python.
