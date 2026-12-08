import joblib
import csv

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
from sklearn.metrics import mean_squared_error
from sklearn.metrics import r2_score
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

        X.append([study_hours, attendance, previous_marks])

        y.append(final_marks)

print("Total students:", len(X))
print("Total features:", len(X[0]))
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("Training records:", len(X_train))
print("Testing records:", len(X_test))
model=LinearRegression()
model.fit(X_train,y_train)
joblib.dump(model, "student_model.pkl")

print("Model saved successfully!")
predictions = model.predict(X_test)

print("Actual marks:", y_test)
print("Predicted marks:", predictions)
mae = mean_absolute_error(y_test, predictions)

print("MAE:", mae)
mse=mean_squared_error(y_test,predictions)
print("MSE:",mse)
rmse = mean_squared_error(y_test, predictions) ** 0.5

print("RMSE:", rmse)
r2 = r2_score(y_test, predictions)

print("R2 Score:", r2)
new_student = [[5, 80, 65]]

new_prediction = model.predict(new_student)

print("Predicted marks for new student:", new_prediction)
print("Coefficients:", model.coef_)
print("Intercept:", model.intercept_)