import joblib

model = joblib.load("student_model.pkl")

new_student = [[5, 80, 65]]

prediction = model.predict(new_student)

print("Predicted marks:", prediction)