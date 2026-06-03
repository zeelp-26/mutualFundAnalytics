import pandas as pd
import os

folder_path = "data/raw"

files = [f for f in os.listdir(folder_path) if f.endswith(".xlsx")]

print(f"Found {len(files)} files\n")

for file in files:

    print("=" * 60)
    print("FILE:", file)

    path = os.path.join(folder_path, file)

    try:
        df = pd.read_excel(path)

        print("Shape:")
        print(df.shape)

        print("\nData Types:")
        print(df.dtypes)

        print("\nFirst 5 Rows:")
        print(df.head())

        print("\nMissing Values:")
        print(df.isnull().sum())

    except Exception as e:
        print("Error:", e)

    print("\n")