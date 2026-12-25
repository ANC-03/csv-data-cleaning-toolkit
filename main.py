import csv
from statistics import quantiles
from math import isfinite
import argparse

def read_csv(filename):
    with open(filename, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.reader(file, strict=True)

        headers = next(reader, None)

        if not headers:
            raise ValueError("The CSV file is empty.")

        rows = []

        for row in reader:
            if not row:
                continue

            if len(row) != len(headers):
                raise ValueError(f"Incorrect number of columns on line {reader.line_num}")

            rows.append(row)

    return headers, rows


def is_missing(value):
    missing_values = {"", "na", "n/a", "null", "none", "nan"}
    return value.strip().lower() in missing_values

def count_missing(rows):
    count = 0

    for row in rows:
        for value in row:
            if is_missing(value):
                count += 1

    return count

def find_missing(headers, rows):
    for i in range(len(rows)):
        for j in range(len(headers)):
            if is_missing(rows[i][j]):
                print("Row:", i + 1, "Column:", headers[j])

def count_duplicates(rows):
    seen = []
    count = 0

    for row in rows:
        if row in seen:
            count += 1
        else:
            seen.append(row)

    return count

def value_type(value):
    try:
        number = float(value)

        if number.is_integer():
            return "integer"
        else:
            return "decimal"

    except ValueError:
        return "text"

def guess_column_type(rows, column_index):
    types = []

    for row in rows:
        value = row[column_index]

        if not is_missing(value):
            types.append(value_type(value))

    if len(types) == 0:
        return "unknown"

    numeric_count = types.count("integer") + types.count("decimal")

    if numeric_count / len(types) >= 0.8:
        if "decimal" in types:
            return "decimal"
        else:
            return "integer"

    elif types.count("text") / len(types) >= 0.8:
        return "text"

    else:
        return "mixed"

def find_type_issues(headers, rows):
    issues = []

    for j in range(len(headers)):
        expected = guess_column_type(rows, j)

        if expected in ("integer", "decimal"):
            for i in range(len(rows)):
                value = rows[i][j]

                if not is_missing(value) and value_type(value) == "text":
                    issues.append((i + 1, headers[j], value))

    return issues

def iqr_limits(numbers):
    q1, q2, q3 = quantiles(numbers, n=4, method="inclusive")

    iqr = q3 - q1

    lower = q1 - 1.5 * iqr
    upper = q3 + 1.5 * iqr

    return lower, upper
def find_outliers(headers, rows):
    outliers = []

    for j in range(len(headers)):
        if guess_column_type(rows, j) not in ("integer", "decimal"):
            continue

        numbers = []
        row_numbers = []

        for i in range(len(rows)):
            value = rows[i][j]

            if not is_missing(value) and value_type(value) in ("integer", "decimal"):
                number = float(value)

                if isfinite(number):
                    numbers.append(number)
                    row_numbers.append(i + 1)

        if len(numbers) < 5:
            continue

        lower, upper = iqr_limits(numbers)

        for k in range(len(numbers)):
            if numbers[k] < lower or numbers[k] > upper:
                outliers.append((row_numbers[k], headers[j], numbers[k]))

    return outliers

def print_report(headers, rows):
    type_issues = find_type_issues(headers, rows)
    outliers = find_outliers(headers, rows)



    print("=" * 40)
    print("CSV DATA QUALITY REPORT")
    print("=" * 40)

    print("Number of rows:", len(rows))
    print("Number of columns:", len(headers))
    print("Missing values:", count_missing(rows))
    print("Duplicate rows:", count_duplicates(rows))
    print("Suspicious values:", len(type_issues) + len(outliers))

    print("\nCOLUMN TYPES")
    for j in range(len(headers)):
        print(headers[j], ":", guess_column_type(rows, j))

    print("\nMISSING VALUE LOCATIONS")
    find_missing(headers, rows)

    print("\nTYPE INCONSISTENCIES")
    for issue in type_issues:
        print(issue)

    print("\nNUMERICAL OUTLIERS")
    for outlier in outliers:
        print(outlier)

    print("\nAnalysis complete.")


def main():
    parser = argparse.ArgumentParser(
        description="CSV Data-Cleaning Toolkit"
    )

    parser.add_argument("filename", help="Path to the CSV file")
    args = parser.parse_args()

    try:
        headers, rows = read_csv(args.filename)
        print_report(headers, rows)

    except FileNotFoundError:
        print("Error: File not found.")

    except (ValueError, csv.Error, OSError) as error:
        print("Error:", error)


if __name__ == "__main__":
    main()
