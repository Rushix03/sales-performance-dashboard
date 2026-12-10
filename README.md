# Sales Performance Dashboard | Power BI, Excel, SQL

A portfolio project demonstrating a sales-analysis workflow using **synthetic demo data**. The included CSV contains 50,000 generated records; it is not real company/customer data.

## Project goals
- Prepare and validate sales data.
- Analyze revenue, cost, profit, discounts, categories, and regions with SQL and Python.
- Build an interactive Power BI report using the included guide.

## Repository structure
```text
sales-performance-dashboard/
├── data/
│   └── sales_data_50000.csv
├── docs/
│   └── power_bi_dashboard_guide.md
├── python/
│   └── analyze_sales.py
├── sql/
│   └── sales_analysis.sql
├── .gitignore
├── requirements.txt
└── README.md
```

## Quick start
1. Install Python 3.10+.
2. In a terminal, install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the analysis:
   ```bash
   python python/analyze_sales.py
   ```
4. Open `data/sales_data_50000.csv` in Power BI Desktop and follow `docs/power_bi_dashboard_guide.md`.

## Key measures
- Revenue = sum of `revenue`
- Profit = sum of `profit`
- Profit Margin = Profit / Revenue
- Orders = distinct count of `order_id`
- Units Sold = sum of `quantity`

## Important note
All data is synthetic and generated for demonstration. Findings produced by the analysis are illustrative, not evidence about a real business. Do not claim a specific number of underperforming categories until you run the analysis and verify the results.

## Suggested portfolio screenshots
- Executive overview page
- Category performance page
- Regional performance page
- SQL query output or Python summary
