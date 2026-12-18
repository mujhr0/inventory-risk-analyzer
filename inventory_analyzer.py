import csv
from pathlib import Path


def main():
    csv_path = Path(__file__).with_name("inventory_data.csv")

    try:
        with csv_path.open(mode="r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for row_number, row in enumerate(reader, start=2):
                try:
                    stock_level = int(row["stock_level"])
                    reorder_threshold = int(row["reorder_threshold"])
                except (KeyError, TypeError, ValueError):
                    print(f"Warning: Skipping row {row_number} because its stock level or reorder threshold is missing or invalid.")
                    continue

                if stock_level < reorder_threshold:
                    print(f"{row.get('product_id', '')}: {row.get('category', '')}")
    except FileNotFoundError:
        print(f"Error: Inventory file not found: {csv_path}")


if __name__ == "__main__":
    main()