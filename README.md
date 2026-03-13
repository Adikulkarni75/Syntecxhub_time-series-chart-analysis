# 📊 Sales Time Series & Category Analysis

## Project Overview
This project performs **time series analysis and category-based sales visualization** using Python.  
The goal is to analyze sales trends over time and compare sales performance across different product categories.

The project generates multiple visualizations and exports a summary report automatically.

---

## Features
- Sales trend visualization using **line charts**
- **Moving average trend analysis**
- **Monthly and quarterly sales aggregation**
- **Category comparison using bar charts**
- **Category share using pie charts**
- Automatic export of charts as **PNG files**
- Automated **summary report generation**

---

## Project Structure

```
sales-data-analysis
│
├── charts
│   ├── sales_over_time.png
│   ├── monthly_sales.png
│   ├── quarterly_sales.png
│   ├── category_sales.png
│   └── category_share.png
│
├── data
│   └── sales_data.csv
│
├── reports
│   └── summary.txt
│
├── src
│   ├── data_loader.py
│   ├── data_processor.py
│   ├── visualization.py
│   └── main.py
│
├── requirements.txt
└── README.md
```

---

## Technologies Used

- Python  
- Pandas  
- Matplotlib  
- Seaborn  

---

## Chart Explanation

### Line Chart
Used to visualize **sales trends over time**. It helps identify patterns and fluctuations in sales.

### Moving Average
A moving average line is added to smooth short-term fluctuations and highlight the overall trend.

### Bar Chart
Bar charts are used to **compare sales between categories and time periods**.

### Pie Chart
Pie charts display the **percentage contribution of each category** to total sales.

---

## How to Run the Project

Install dependencies:

```
pip install -r requirements.txt
```

Run the analysis:

```
python src/main.py
```

The script will generate charts in the **charts/** folder and a summary report in the **reports/** folder.

---

## Output

Generated charts:

- Sales trend over time
- Monthly sales trend
- Quarterly sales comparison
- Category sales comparison
- Category share distribution

Summary report:

```
reports/summary.txt
```

---

## Learning Outcomes

This project demonstrates:

- Time series data analysis
- Data aggregation techniques
- Business data visualization
- Professional Python project structure
- Automated reporting

---

## Author

Aditya Kulkarni  
B.Tech Data Science