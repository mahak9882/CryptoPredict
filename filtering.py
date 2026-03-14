#filtering
import pandas as pd
import os
import glob

# Base directory
base_dir = r"D:\mahak\university\Infosys_Internship"

# Folders to process
folders = ["DAILY", "HOURLY"]

# Columns to keep
columns_to_keep = [
    "TIMESTAMP", "TOTAL_INDEX_UPDATES", "VOLUME", "QUOTE_VOLUME", "TYPE",
    "MARKET", "INSTRUMENT", "OPEN", "HIGH", "LOW", "CLOSE",
    "DATETIME", "DATE", "TIME"
]

for folder in folders:
    folder_path = os.path.join(base_dir, folder)
    
    # Get all *_cleaned.csv files in this folder
    csv_files = glob.glob(os.path.join(folder_path, "*_cleaned.csv"))
    
    for file in csv_files:
        try:
            df = pd.read_csv(file)
            
            # Keep only selected columns
            df_filtered = df[[col for col in columns_to_keep if col in df.columns]]
            
            # Overwrite original file (⚠️ careful!)
            df_filtered.to_csv(file, index=False)
            
            print(f"✅ Processed: {file}")
        except Exception as e:
            print(f"❌ Error processing {file}: {e}")
