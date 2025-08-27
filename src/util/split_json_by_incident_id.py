import json
import os
import sys

def split_json_by_incident_id(input_file_path, output_directory):
    """
    Splits a single JSON file containing a list of objects into multiple JSON files.
    Each new file is named after the 'Incident ID' key from the original data.

    Args:
        input_file_path (str): The path to the input JSON file.
        output_directory (str): The path to the directory where the new JSON files will be saved.
    """
    try:
        # Check if the input file exists
        if not os.path.exists(input_file_path):
            print(f"❌ Error: File JSON tidak ditemukan di: {input_file_path}")
            return

        # Create the output directory if it does not exist
        if not os.path.exists(output_directory):
            os.makedirs(output_directory)
            print(f"📁 Direktori output '{output_directory}' berhasil dibuat.")

        # Read the entire JSON file
        with open(input_file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)

        # Check if the loaded data is a list
        if not isinstance(data, list):
            print("❌ Error: Format file JSON tidak valid. Harap gunakan array objek.")
            return

        print(f"✅ Mulai memproses {len(data)} entri...")
        
        # Iterate over each object in the list
        for item in data:
            # Check if 'Incident ID' key exists in the object
            if "Incident ID" in item:
                # Sanitize the filename to remove any invalid characters
                incident_id = item["Incident ID"].replace('/', '_')
                output_filename = f"{incident_id}.json"
                output_file_path = os.path.join(output_directory, output_filename)

                # Write the single object to a new JSON file
                with open(output_file_path, 'w', encoding='utf-8') as out_f:
                    json.dump(item, out_f, indent=2, ensure_ascii=False)
                
                print(f"   -> File '{output_filename}' berhasil disimpan.")
            else:
                print("⚠️ Peringatan: Salah satu objek tidak memiliki kunci 'Incident ID'. Entri ini dilewati.")

        print(f"\n✨ Selesai. Total {len(data)} file berhasil dibuat.")

    except json.JSONDecodeError as e:
        print(f"❌ Error saat membaca file JSON: {e}")
    except Exception as e:
        print(f"❌ Terjadi kesalahan tak terduga: {e}")

# --- Contoh Penggunaan dari Command Line ---

if __name__ == "__main__":
    # Get arguments from the command line
    # sys.argv[0] is the script name itself
    # sys.argv[1] should be the input file path
    # sys.argv[2] should be the output directory
    if len(sys.argv) != 3:
        print(f"""
Penggunaan: python {os.path.basename(sys.argv[0])} <file_input.json> <direktori_output>

Contoh:
  python split_json.py incidents.json output_folder
""")
    else:
        input_file = sys.argv[1]
        output_dir = sys.argv[2]
        split_json_by_incident_id(input_file, output_dir)