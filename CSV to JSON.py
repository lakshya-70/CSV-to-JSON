#64th github project --> CSV to JSON
print('----------CSV to JSON----------')
import csv
import json


def main():
    print("CSV TO JSON CONVERTER")

    csv_file = input("Input CSV file name: ").strip()
    if not csv_file:
        return

    json_file = input("Output JSON file name: ").strip()
    if not json_file:
        return
    if not json_file.endswith(".json"):
        json_file += ".json"

    try:
        with open(csv_file, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            data = list(reader)
    except FileNotFoundError:
        print(f"Error: Could not find '{csv_file}'.")
        return
    except Exception as e:
        print(f"Error reading CSV: {e}")
        return

    try:
        with open(json_file, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)
        print(f"Successfully converted {len(data)} rows to '{json_file}'.")
    except Exception as e:
        print(f"Error writing JSON: {e}")

main()