"""Analyze the synthetic sales dataset and export summary tables."""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "sales_data_50000.csv"
OUTPUT = ROOT / "outputs"
OUTPUT.mkdir(exist_ok=True)

df = pd.read_csv(DATA, parse_dates=["order_date"])
required = ["order_id", "order_date", "region", "category", "quantity", "revenue", "cost", "profit"]
missing_cols = sorted(set(required) - set(df.columns))
if missing_cols:
    raise ValueError(f"Missing required columns: {missing_cols}")

df = df.drop_duplicates(subset=["order_id"]).copy()
for col in ["quantity", "revenue", "cost", "profit"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")
df = df.dropna(subset=["order_id", "order_date", "revenue", "profit"])

kpis = pd.DataFrame([{
    "orders": df["order_id"].nunique(),
    "units_sold": int(df["quantity"].sum()),
    "revenue": round(df["revenue"].sum(), 2),
    "cost": round(df["cost"].sum(), 2),
    "profit": round(df["profit"].sum(), 2),
    "profit_margin_pct": round(100 * df["profit"].sum() / df["revenue"].sum(), 2)
}])
category = df.groupby("category", as_index=False).agg(
    orders=("order_id", "nunique"),
    revenue=("revenue", "sum"),
    profit=("profit", "sum"),
    units_sold=("quantity", "sum")
)
category["profit_margin_pct"] = 100 * category["profit"] / category["revenue"]
region = df.groupby("region", as_index=False).agg(
    orders=("order_id", "nunique"),
    revenue=("revenue", "sum"),
    profit=("profit", "sum")
)
region["profit_margin_pct"] = 100 * region["profit"] / region["revenue"]

kpis.to_csv(OUTPUT / "kpi_summary.csv", index=False)
category.to_csv(OUTPUT / "category_summary.csv", index=False)
region.to_csv(OUTPUT / "region_summary.csv", index=False)

print("KPI summary")
print(kpis.to_string(index=False))
print("\nCategory summary")
print(category.sort_values("profit", ascending=True).round(2).to_string(index=False))
print("\nRegional summary")
print(region.sort_values("revenue", ascending=False).round(2).to_string(index=False))
print(f"\nSaved summaries in: {OUTPUT}")
