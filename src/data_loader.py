import pandas as pd

def load_data(file_path):
    """
    Load sales dataset and convert date column to datetime
    """
    df = pd.read_csv(file_path)
    df['date'] = pd.to_datetime(df['date'])
    return df