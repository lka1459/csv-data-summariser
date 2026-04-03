# CSV Data Summariser 📊

A Python tool that reads CSV files and provides a simple summary of the dataset, including column information and basic statistics.

## Features
- Reads CSV files using Python's built-in `csv` module
- Extracts column names
- Counts total number of rows
- Detects numeric data in columns
- Calculates averages for numeric columns
- Handles invalid file paths safely

## Example CSV Format
name,age,salary
John,25,50000
Sarah,30,60000
Mike,28,55000

## Example Output
Columns: ['name', 'age', 'salary']
Row Count: 3
age count: 3
Average of age: 27.67
salary count: 3
Average of salary: 55000.0
name: No numeric data

## How It Works
1. User inputs a file path
2. Program validates the file
3. CSV is read using `DictReader`
4. Data is processed column-by-column
5. Numeric values are extracted and analysed
6. Summary statistics are displayed

## Technologies Used
- Python
- csv
- pathlib
- statistics
- typing
