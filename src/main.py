import os
from data_loader import load_data
from data_processor import add_time_features, aggregate_sales
from visualization import *

print("Starting Sales Analysis Project...")

# Get project root directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

data_path = os.path.join(BASE_DIR, "data", "sales_data.csv")
charts_path = os.path.join(BASE_DIR, "charts")
reports_path = os.path.join(BASE_DIR, "reports")

# Load data
df = load_data(data_path)
print("Dataset loaded")

# Process data
df = add_time_features(df)
print("Time features added")

sales_time, monthly_sales, quarterly_sales, category_sales = aggregate_sales(df)
print("Aggregation completed")

# Generate charts
plot_sales_over_time(sales_time)
plot_monthly_sales(monthly_sales)
plot_quarterly_sales(quarterly_sales)
plot_category_bar(category_sales)
plot_category_pie(category_sales)

print("Charts generated")

# Generate summary
total_sales = df['sales'].sum()
top_category = category_sales.idxmax()
best_month = monthly_sales.idxmax()

summary = f"""
Sales Data Analysis Summary
---------------------------

Total Sales: {total_sales}

Top Category: {top_category}

Best Performing Month: {best_month}
"""

summary_file = os.path.join(reports_path, "summary.txt")

with open(summary_file, "w") as f:
    f.write(summary)

print("Summary report generated")
print("Analysis complete!")