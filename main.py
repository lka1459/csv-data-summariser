import csv
import statistics as stat
from pathlib import Path
from typing import List, Dict

#Input file path
csv_file: Path = Path(input("Enter file path for CSV file: "))

#Validate file path
try:
    csv_file.resolve(strict=True)
except FileNotFoundError:
    print("File path invalid.")
    is_valid: bool = False
else:
    print("File found.")
    is_valid: bool = True

#Generates Summary
def main() -> str:
    columns: List[str] = []
    datalist: Dict[str, str] = []
    column_data: Dict[str, List[float]] = {}
    output: str = ""

    with csv_file.open(mode='r', encoding='utf-8') as csvfile:
        csvreader: Dict[str, str] = csv.DictReader(csvfile)
        field: Dict[str, str] = next(csvreader)
        for fieldy in field:
            columns.append(fieldy)
            column_data[fieldy] = []

        for row in csvreader:
            datalist.append(row)
                        
        for row in datalist:
                    for item in columns:
                        cell_value: str = row[item].strip()
                        try:
                            # Try to convert to float (handles integers and decimals)
                            num_value: float = float(cell_value)
                            column_data[item].append(num_value)
                        except ValueError:
                            # Skip non-numeric cells
                            pass
        
        rowsCount: int = csvreader.line_num - 1

        output += f"Columns: {columns}\n"
        output += f"Row Count: {rowsCount}\n"

        for col, values in column_data.items():
             if values:
                output += f"{col} count: {len(values)}\n"
                output += f"Average of {col}: {stat.mean(values)}\n"
             else:
                output += f"{col}: No numeric data\n"


        return output.strip()

#Runs the Summary if the file path was validated
if is_valid:
    print(main())