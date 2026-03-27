import pandas as pd
filepath = 'orders.csv'

def read_data(filepath):
    """
    Reads a CSV file into a pandas DataFrame.
    Returns the DataFrame or raises an error if file not found.
    """
    try:
        df = pd.read_csv(filepath)
        print(f"Loaded {len(df)} rows from {filepath}")
        return df
    except FileNotFoundError:
        print(f"Error: file not found — {filepath}")
        raise

def clean_data(df):
    """
    Cleans the raw DataFrame.
    - Drops duplicate order_ids
    - Fills null amounts with 0
    - Filters only completed orders
    Returns cleaned DataFrame.
    """
    df = df.drop_duplicates(subset=['order_id'])
    df = df.fillna({'amount': 0})
    df = df[df['status'] == 'completed']
    print(f"Cleaned data: {len(df)} rows remaining")
    return df

def transform_and_write(df, output_path):
    """
    Adds a revenue_tier column and writes output to Parquet.
    Returns None.
    """
    df['revenue_tier'] = df['amount'].apply(
        lambda x: 'high' if x >= 500 else 'low'
    )
    try:
        df.to_parquet(output_path, index=False)
        print(f"Written to {output_path}")
    except Exception as e:
        print(f"Error writing file: {e}")
        raise

if __name__ == "__main__":
    raw_df = read_data('orders.csv')
    clean_df = clean_data(raw_df)
    transform_and_write(clean_df, 'orders_clean.parquet')
    print("ETL complete.")