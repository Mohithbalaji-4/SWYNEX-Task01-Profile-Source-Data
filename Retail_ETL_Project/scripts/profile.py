import sys
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
FIELDS = ["event_id", "order_id", "updated_at", "region", "amount", "status"]

source = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "input" / "practice-data.csv"
name = "profile_report.txt" if len(sys.argv) == 1 else f"profile_report_{source.stem}.txt"
report = ROOT / "output" / name

lines = ["RETAIL ETL - SOURCE DATA PROFILE", f"Input file: {source.name}"]

try:
    df = pd.read_csv(source, dtype=str, keep_default_na=False)
except (FileNotFoundError, pd.errors.EmptyDataError) as error:
    df = None
    lines.append(f"FAIL: could not read input ({type(error).__name__})")

if df is not None:
    lines.append(f"Rows: {len(df)}   Columns: {len(df.columns)}")
    missing_cols = [c for c in FIELDS if c not in df.columns]
    if missing_cols:
        lines.append(f"FAIL: missing columns {missing_cols}")
    elif df.empty:
        lines.append("FAIL: no data rows")
    else:
        blank = df[FIELDS].apply(lambda c: c.str.strip().eq(""))
        times = pd.to_datetime(df["updated_at"], format="%Y-%m-%dT%H:%M:%SZ",
                               errors="coerce", utc=True)
        amounts = pd.to_numeric(df["amount"], errors="coerce")
        checks = {
            "Blank values": int(blank.sum().sum()),
            "Fully duplicate rows": int(df.duplicated().sum()),
            "Duplicate event_id": int(df["event_id"].duplicated().sum()),
            "Duplicate order_id": int(df["order_id"].duplicated().sum()),
            "Invalid timestamps": int(times.isna().sum()),
            "Invalid or negative amounts": int((amounts.isna() | (amounts < 0)).sum()),
        }
        lines += [f"{label}: {count}" for label, count in checks.items()]
        lines.append(f"Earliest updated_at: {times.min()}")
        lines.append(f"Latest updated_at: {times.max()}")
        for column in ["region", "status"]:
            lines.append(f"{column} counts: {df[column].value_counts().to_dict()}")
        lines.append("RESULT: " + ("FAIL" if any(checks.values()) else "PASS"))

report.parent.mkdir(exist_ok=True)
report.write_text("\n".join(lines) + "\n", encoding="utf-8")
print("\n".join(lines))
print(f"\nSaved to {report}")

if df is not None:
    print("\nFirst 5 rows:")
    print(df.head())
    print("\nData types:")
    print(df.dtypes)