def add_time_features(df):
    """
    Add month and quarter columns to dataset
    """
    df['month'] = df['date'].dt.to_period('M')
    df['quarter'] = df['date'].dt.to_period('Q')
    return df


def aggregate_sales(df):
    """
    Aggregate sales for time series and category analysis
    """

    # sales by date
    sales_time = df.groupby('date')['sales'].sum()

    # monthly sales
    monthly_sales = df.groupby('month')['sales'].sum()

    # quarterly sales
    quarterly_sales = df.groupby('quarter')['sales'].sum()

    # category sales
    category_sales = df.groupby('category')['sales'].sum()

    return sales_time, monthly_sales, quarterly_sales, category_sales