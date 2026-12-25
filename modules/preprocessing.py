import pandas as pd
import os


def load_and_clean_data():

    # Get project directory
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    file_path = os.path.join(BASE_DIR, "data", "ayush_data.csv")

    # Load dataset
    df = pd.read_csv(file_path)

    # Convert date column
    df["date"] = pd.to_datetime(df["date"], errors="coerce")

    # Remove duplicate records
    df = df.drop_duplicates()

    # Remove invalid rows
    df = df.dropna(subset=[
        "date",
        "district",
        "disease",
        "cases"
    ])

    # Convert numerical columns
    numerical_columns = [
        "cases",
        "latitude",
        "longitude",
        "rainfall",
        "temperature"
    ]

    for column in numerical_columns:
        df[column] = pd.to_numeric(
            df[column],
            errors="coerce"
        )

    # Remove rows with invalid numerical values
    df = df.dropna(subset=numerical_columns)

    # Ensure cases are non-negative
    df = df[df["cases"] >= 0]

    # Extract date features
    df["year"] = df["date"].dt.year
    df["month"] = df["date"].dt.month

    # Sort records
    df = df.sort_values(
        by=["district", "disease", "date"]
    ).reset_index(drop=True)

    return df


if __name__ == "__main__":

    data = load_and_clean_data()

    print("\nDATA PREPROCESSING SUCCESSFUL")
    print("--------------------------------")

    print("Total Records:", len(data))
    print("Total Districts:", data["district"].nunique())
    print("Total Diseases:", data["disease"].nunique())

    print("\nMissing Values:")
    print(data.isnull().sum())

    print("\nCleaned Dataset:")
    print(data.head())