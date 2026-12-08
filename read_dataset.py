import csv

X = []
y = []

with open("dataset.csv", "r") as file:

    reader = csv.reader(file)

    header = next(reader)

    for row in reader:

        study_hours = float(row[0])
        attendance = float(row[1])
        previous_marks = float(row[2])
        final_marks = float(row[3])

        X.append([
            study_hours,
            attendance,
            previous_marks
        ])

        y.append(final_marks)

print("Input features (X):")
print(X)

print("Target variable (y):")
print(y)

print("Total records:", len(X))