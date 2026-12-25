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


headers, rows = read_csv("lab_data.csv")

print("Headers:", headers)
print("Rows:", rows)
print("Number of columns:", len(headers))
print("Number of rows:", len(rows))
print("Missing values:", count_missing(rows))
find_missing(headers, rows)
print("Duplicate rows:", count_duplicates(rows))
print("Type issues:")
for i, col, value in find_type_issues(headers, rows):
    print(f"Row {i}, Column '{col}': Expected {guess_column_type(rows, headers.index(col))}, but found '{value}'")
print("Type issues:", find_type_issues(headers, rows))