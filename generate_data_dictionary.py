import pandas as pd
import sys
import os

def generate_data_dictionary(csv_path, output_folder):
    # Read CSV
    df = pd.read_csv(csv_path)

    # Build dictionary
    dictionary = pd.DataFrame({
        'Column Name': df.columns,
        'Data Type': df.dtypes.astype(str),
        'Missing Values (%)': round(df.isnull().mean() * 100, 2),
        'Unique Values': df.nunique(),
        'Sample Value': [
            df[col].dropna().iloc[0] if not df[col].dropna().empty else None 
            for col in df.columns
        ],
        'Description': ['Auto-generated or user-defined' for _ in df.columns]
    })

    # Save dictionary as Excel
    file_name = os.path.splitext(os.path.basename(csv_path))[0]
    output_path = os.path.join(output_folder, f"{file_name}_data_dictionary.xlsx")

    dictionary.to_excel(output_path, index=False)
    print(f"✅ Data dictionary saved to: {output_path}")


if __name__ == "__main__":
    # Allow manual run in Terminal
    if len(sys.argv) != 3:
        print("Usage: python generate_data_dictionary.py <input_csv_path> <output_folder>")
        sys.exit(1)

    csv_file = sys.argv[1]
    output_dir = sys.argv[2]
    generate_data_dictionary(csv_file, output_dir)
