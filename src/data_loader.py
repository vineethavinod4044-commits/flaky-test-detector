import pandas as pd

def load_test_data(file_path="data/test_results.csv"):
    """
    Load the test results CSV file into a pandas DataFrame
    """
    try:
        df = pd.read_csv(file_path)
        print("Data loaded successfully!")
        print(f"Total records: {len(df)}")
        return df
    except FileNotFoundError:
        print("Error: File not found. Please check the path.")
        return None
    except Exception as e:
        print(f"Error loading data: {e}")
        return None