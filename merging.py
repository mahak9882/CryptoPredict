# merging
import pandas as pd
import os

# Paths to your daily and hourly folders
daily_path = r"D:\mahak\university\Infosys_Internship\DAILY"
hourly_path = r"D:\mahak\university\Infosys_Internship\HOURLY"

# Function to merge all CSVs in a folder
def merge_csv(folder, merged_filename):
    all_dfs = []
    for file in os.listdir(folder):
        if file.endswith("_cleaned.csv"):  # merge only cleaned files
            df = pd.read_csv(os.path.join(folder, file))
            all_dfs.append(df)

    merged_df = pd.concat(all_dfs, ignore_index=True)
    merged_file = os.path.join(folder, merged_filename)
    merged_df.to_csv(merged_file, index=False)

    print(f"📌 Merged file saved: {merged_file} ({len(merged_df)} rows)")

# Merge DAILY and HOURLY
merge_csv(daily_path, "merged_daily_cleaned.csv")
merge_csv(hourly_path, "merged_hourly_cleaned.csv")
