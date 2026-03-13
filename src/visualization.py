import matplotlib.pyplot as plt
import seaborn as sns
import os

sns.set_theme(style="whitegrid", palette="deep")

# ensure charts folder exists
os.makedirs("charts", exist_ok=True)


def plot_sales_over_time(data):

    plt.figure(figsize=(10,5))

    # original sales line
    plt.plot(data.index, data.values, marker='o', label="Daily Sales")

    # moving average trend
    moving_avg = data.rolling(window=3).mean()
    plt.plot(data.index, moving_avg, linestyle="--", label="3-Period Moving Average")

    plt.title("Sales Trend Over Time")
    plt.xlabel("Date")
    plt.ylabel("Sales")

    plt.legend()

    plt.tight_layout()

    plt.savefig("charts/sales_over_time.png", dpi=300)

    plt.close()


def plot_monthly_sales(data):

    plt.figure(figsize=(10,5))
    data.plot(marker='o')

    plt.title("Monthly Sales Trend")
    plt.xlabel("Month")
    plt.ylabel("Sales")

    plt.tight_layout()
    plt.savefig("charts/monthly_sales.png")
    plt.close()


def plot_quarterly_sales(data):

    plt.figure(figsize=(8,5))
    data.plot(kind="bar")

    plt.title("Quarterly Sales")
    plt.xlabel("Quarter")
    plt.ylabel("Sales")

    plt.tight_layout()
    plt.savefig("charts/quarterly_sales.png")
    plt.close()


def plot_category_bar(data):

    plt.figure(figsize=(8,5))

    sns.barplot(x=data.index, y=data.values)

    plt.title("Total Sales by Category")
    plt.xlabel("Product Category")
    plt.ylabel("Total Sales")

    plt.tight_layout()

    plt.savefig("charts/category_sales.png", dpi=300)

    plt.close()


def plot_category_pie(data):

    plt.figure(figsize=(6,6))

    plt.pie(
        data.values,
        labels=data.index,
        autopct='%1.1f%%',
        startangle=90
    )

    plt.title("Sales Distribution by Category")

    plt.tight_layout()

    plt.savefig("charts/category_share.png", dpi=300)

    plt.close()