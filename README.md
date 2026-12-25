# csv-data-cleaning-toolkit

A Python command-line tool for inspecting and reporting data-quality issues in CSV files.
**Topic Code:** SE307-12  
**Course:** Programming with Python  
**Project Type:** Individual  
**Student:** Abdul Rahman NIMR CHARKIE  
**Student Number:** 240208914  
**GitHub Username:** ANC-03

## Project Description

The CSV Data-Cleaning Toolkit is a Python command-line program
that inspects CSV files and identifies potential data quality
problems before further analysis.

As a chemical engineering student, I chose this project because
reliable data is important in laboratory experiments, process
monitoring and engineering calculations.

## Features

- Reading CSV files with different column names
- Detecting missing values and their locations
- Counting duplicate rows
- Automatically guessing column data types
- Detecting data type inconsistencies
- Detecting numerical outliers using the IQR method
- Generating a clear text report
- Handling file and formatting errors

## Requirements

- Python 3.10 or newer is recommended.
- No external packages need to be installed.

## How to Run

Open a terminal in the project folder and run:

```bash
python main.py lab_data.csv
```

To analyze another dataset:

```bash
python main.py inventory.csv
```

To display help:

```bash
python main.py --help
```

## Project Structure

```text
csv-data-cleaning-toolkit/
    main.py
    lab_data.csv
    inventory.csv
    invalid.csv
    README.md
```

## Libraries Used

- csv: Used to read CSV files and access their data.
- statistics: Used to calculate quartiles for outlier detection.
- math: Used to check whether numerical values are finite.
- argparse: Used to allow the user to enter the filename through the terminal.

## Data Sources

All example datasets were created for testing and demonstration.
They do not contain real personal or confidential data.

## Limitations

The toolkit uses general statistical rules and an 80% threshold
for type guessing. Suspicious values are not necessarily
incorrect and require manual review.

The program supports comma-separated UTF-8 files and does
not automatically modify the original dataset.

## Contributions and AI Assistance

I worked on this project individually, testing each function
and managing my GitHub repository.

I used ChatGPT for step-by-step guidance, code examples,
understanding unfamiliar Python concepts, generating sample
datasets for testing, and preparing the documentation.

## Presentation Video

Video link: To be added after recording.
