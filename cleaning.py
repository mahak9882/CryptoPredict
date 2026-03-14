#cleaning
import pandas as pd
import os

# Paths to your daily and hourly folders
daily_path = r"D:\mahak\university\Infosys_Internship\DAILY"
hourly_path = r"D:\mahak\university\Infosys_Internship\HOURLY"

# Function to clean each CSV
def clean_csv(file_path):
    df = pd.read_csv(file_path)

    # Convert timestamp to datetime (assuming seconds, if ms use unit="ms")
    df["DATETIME"] = pd.to_datetime(df["TIMESTAMP"], unit="s", errors="coerce")
    df["DATE"] = df["DATETIME"].dt.date
    df["TIME"] = df["DATETIME"].dt.time

    # Drop rows where CLOSE < 1
    df = df[df["CLOSE"] >= 1]

    # Save cleaned file
    base, ext = os.path.splitext(file_path)
    new_file = base + "_cleaned" + ext
    df.to_csv(new_file, index=False)

    print(f"✅ Cleaned: {file_path} -> {new_file} ({len(df)} rows)")
    return new_file


# Process all CSVs in both folders
for folder in [daily_path, hourly_path]:
    for file in os.listdir(folder):
        if file.endswith(".csv"):
            clean_csv(os.path.join(folder, file))
