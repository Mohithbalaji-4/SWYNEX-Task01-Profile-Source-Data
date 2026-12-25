# Retail ETL: Source Data Profiling

## Setup
Python with pandas: `py -m pip install pandas`

Run from the project folder: `py scripts\profile.py`

To test another file: `py scripts\profile.py input\<file>.csv`

## Workflow
input/practice-data.csv -> scripts/profile.py -> output/profile_report.txt

The original data is only read, never changed.

## Findings
- 160 rows, 6 columns
- No blank values or duplicate rows
- No duplicate event_id or order_id
- No invalid timestamps or amounts
- Updates run from 2026-01-01 08:00 to 2026-01-07 23:00 UTC

## Assumptions
- event_id and order_id are each unique
- updated_at is UTC, formatted YYYY-MM-DDTHH:MM:SSZ
- amount is a non-negative number
- No field is blank

## Validation
Three test cases are recorded in the validation template.
synthetic_empty.csv and synthetic_duplicate.csv are synthetic test files.

## Limitations
region and status values are counted but not checked against an allowed list.
The data dictionary gives no currency or unit for amount.
Unique IDs and non-negative amounts are my own assumptions.

## Tools and Steps
Tools: VS Code, Python, pandas.
1. Read the practice data as text.
2. Check blanks, duplicates, IDs, timestamps and amounts.
3. Save the profile report.
4. Test normal, empty and duplicate ID inputs.

## Data
practice-data.csv is the supplied synthetic (fictional) practice data.
working-copy.csv is an unchanged copy of it.
