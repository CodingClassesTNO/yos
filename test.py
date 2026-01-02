import os
import tarfile
import urllib.request
import pandas as pd

# Default path where the dataset folder will be created/extracted
HOUSING_PATH = "datasets/housing"
# HOUSING_URL = ""


def fetch_housing_data(housing_url=HOUSING_URL, housing_path=HOUSING_PATH):
    """
    Downloads the housing.tgz file (if not already present)
    and extracts it into the specified housing_path directory.
    """
    # Create directory if needed
    os.makedirs(housing_path, exist_ok=True)
    
    tgz_path = os.path.join(housing_path, "housing.tgz")

    # Download only if the tgz file does not already exist
    if not os.path.isfile(tgz_path):
        print("Downloading housing dataset...")
        urllib.request.urlretrieve(housing_url, tgz_path)
    else:
        print("housing.tgz already exists. Skipping download.")

    # Extract dataset
    print("Extracting housing.tgz...")
    with tarfile.open(tgz_path) as housing_tgz:
        housing_tgz.extractall(path=housing_path)
    
    print("Dataset ready at:", housing_path)


def load_housing_data(housing_path=HOUSING_PATH):
    """
    Loads housing.csv from the given directory path.
    Returns it as a pandas DataFrame.
    """
    csv_path = os.path.join(housing_path, "housing.csv")
    
    if not os.path.isfile(csv_path):
        raise FileNotFoundError(
            f"housing.csv not found in {housing_path}. "
            f"Make sure fetch_housing_data() has been run."
        )
    
    return pd.read_csv(csv_path)


# --- Run functions ---
fetch_housing_data()
housing = load_housing_data()
housing.head()
