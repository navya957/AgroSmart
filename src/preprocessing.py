
import pandas as pd
from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parents[1]

# Dataset location
DATA_PATH = BASE_DIR / "dataset" / "Crop_recommendation.csv"

# Required columns
REQUIRED_COLUMNS = [
    "N",
    "P",
    "K",
    "temperature",
    "humidity",
    "ph",
    "rainfall",
    "label"
]


def load_dataset():

    print("Loading AgroSmart dataset...")

    if not DATA_PATH.exists():
        raise FileNotFoundError(
            f"Dataset not found: {DATA_PATH}"
        )

    df = pd.read_csv(DATA_PATH)

    # Check required columns
    missing_columns = [
        col for col in REQUIRED_COLUMNS
        if col not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing columns: {missing_columns}"
        )

    # Keep required columns
    df = df[REQUIRED_COLUMNS].copy()

    # Remove duplicate records
    df = df.drop_duplicates()

    # Remove missing values
    df = df.dropna()

    # Convert numerical columns
    numeric_columns = REQUIRED_COLUMNS[:-1]

    for col in numeric_columns:
        df[col] = pd.to_numeric(
            df[col], errors="coerce"
        )

    df = df.dropna()

    # Remove invalid numerical values
    df = df[
        (df[numeric_columns] >= 0).all(axis=1)
    ]

    df = df.reset_index(drop=True)

    return df


if __name__ == "__main__":

    data = load_dataset()

    OUTPUT_DIR = BASE_DIR / "outputs"
    OUTPUT_DIR.mkdir(exist_ok=True)

    output_file = OUTPUT_DIR / "cleaned_crop_data.csv"

    data.to_csv(output_file, index=False)

    print("\nCleaned dataset saved successfully!")
    print("File location:", output_file)

    print("\nDataset shape:")
    print(data.shape)

    print("\nCrop categories:")
    print(data["label"].value_counts())

    print("\nMissing values:")
    print(data.isnull().sum())

    print("\nDataset preparation completed!")
