import csv
import json
import sys
from pathlib import Path

def csv_to_json(csv_file_path, json_file_path):
    """
    Reads a semicolon-delimited CSV file, converts its content to JSON,
    and saves it to a specified file.
    
    Args:
        csv_file_path (str): Path to the input CSV file.
        json_file_path (str): Path to the output JSON file.
    """
    try:
        csv_path = Path(csv_file_path)
        json_path = Path(json_file_path)

        if not csv_path.is_file():
            print(f"❌ Error: CSV file not found at: {csv_file_path}")
            return

        json_data = []
        with open(csv_path, mode='r', encoding='utf-8') as csv_file:
            # Use csv.reader with semicolon as the delimiter
            csv_reader = csv.reader(csv_file, delimiter=';')
            
            # Get the headers from the first row
            headers = [header.strip() for header in next(csv_reader)]
            
            # Iterate through the remaining rows and build the JSON data
            for row in csv_reader:
                row_dict = {
                    headers[i]: value.strip()
                    for i, value in enumerate(row)
                }
                json_data.append(row_dict)

        with open(json_path, mode='w', encoding='utf-8') as json_file:
            json.dump(json_data, json_file, indent=2)

        print(f"✅ Successfully converted CSV to JSON.")
        print(f"   Input CSV  : {csv_file_path}")
        print(f"   Output JSON: {json_file_path}")

    except Exception as e:
        print(f"❌ An error occurred: {e}")

# --- Handle Command Line Input ---

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("""
Usage: python script_name.py <csv_file_name> <json_file_name>

Example:
  python convert_cli.py data.csv data.json
""")
    else:
        input_csv_path = sys.argv[1]
        output_json_path = sys.argv[2]
        csv_to_json(input_csv_path, output_json_path)