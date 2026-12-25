import csv

def read_csv(filename):
    with open(filename, "r", encoding="utf-8") as file:
        reader = csv.reader(file)

        headers = next(reader)
        rows = []

        for row in reader:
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


headers, rows = read_csv("lab_data.csv")

print("Headers:", headers)
print("Rows:", rows)
print("Number of columns:", len(headers))
print("Number of rows:", len(rows))
print("Missing values:", count_missing(rows))
find_missing(headers, rows)
print("Duplicate rows:", count_duplicates(rows))