import pandas as pd
import os

# Columns to retain in uppercase
KEEP_COLUMNS = [
    "TIMESTAMP",
    "TOTAL_INDEX_UPDATES",
    "VOLUME",
    "QUOTE_VOLUME",
    "TYPE",
    "MARKET",
    "INSTRUMENT",
    "OPEN",
    "HIGH",
    "LOW",
    "CLOSE",
]

def filter_csv(input_file, output_file):
    try:
        df = pd.read_csv(input_file)
        df.columns = df.columns.str.upper()

        selected = [col for col in KEEP_COLUMNS if col in df.columns]
        if not selected:
            print(f"No matching columns found in {input_file}. Skipping.")
            return

        filtered_df = df[selected]
        filtered_df.to_csv(output_file, index=False)
        print(f"Saved '{output_file}' with {filtered_df.shape[0]} rows and {filtered_df.shape[1]} columns.")
    except Exception as e:
        print(f"Error processing {input_file}: {e}")

def process_all_csv_files(folder):
    for filename in os.listdir(folder):
        if filename.endswith(".csv"):
            input_path = os.path.join(folder, filename)
            output_filename = filename.replace(".csv", "_filtered.csv")
            output_path = os.path.join(folder, output_filename)
            filter_csv(input_path, output_path)
            
# Process all Daily crypto CSVs
process_all_csv_files("Daily_data")

# Process all hourly crypto CSVs
process_all_csv_files("Hourly_data")



