# Power BI Dashboard Guide

## 1. Load the data
1. Open Power BI Desktop.
2. Select **Get data → Text/CSV**.
3. Choose `data/sales_data_50000.csv`.
4. Confirm `order_date` is Date and numeric columns are Decimal Number or Whole Number.
5. Select **Transform Data** and check for errors, blanks, and duplicate `order_id` values.

## 2. Create DAX measures
```DAX
Total Revenue = SUM(sales_data_50000[revenue])

Total Profit = SUM(sales_data_50000[profit])

Total Cost = SUM(sales_data_50000[cost])

Total Orders = DISTINCTCOUNT(sales_data_50000[order_id])

Units Sold = SUM(sales_data_50000[quantity])

Profit Margin % = DIVIDE([Total Profit], [Total Revenue], 0)
```
Format `Profit Margin %` as Percentage.

## 3. Suggested report pages
### Executive Overview
- Card visuals: Total Revenue, Total Profit, Total Orders, Profit Margin %.
- Line chart: Revenue and Profit by month.
- Bar chart: Revenue by region.
- Slicers: Order Date, Region, Category.

### Category Analysis
- Bar chart: Revenue and Profit by Category.
- Matrix: Category × Region with Revenue, Profit, Profit Margin %.
- Scatter chart: Revenue vs Profit by product (optional).

### Regional Analysis
- Map or bar chart: Revenue by State/Region.
- Matrix: Region, State, Orders, Revenue, Profit, Profit Margin %.

## 4. Interactions
- Use Edit interactions so slicers filter relevant visuals.
- Add drill-through from Region to State detail if useful.
- Add informative titles and tooltips.
- Keep number formats consistent (currency for revenue/profit).

## 5. Validate before publishing
- Compare Power BI totals with `outputs/kpi_summary.csv` from the Python analysis.
- Check that category and region totals add up to the overall totals.
- Take screenshots of each finished report page for your portfolio.

## 6. Portfolio accuracy
The included data is synthetic. Describe insights as findings from a generated demo dataset, not from a real company. The repository does not contain a `.pbix` report file; create and save your own Power BI report in Power BI Desktop.
