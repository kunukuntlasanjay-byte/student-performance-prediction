
# Student Performance Prediction System

## Project Overview

The Student Performance Prediction System is a Machine Learning project that predicts a student's final examination marks based on:

- Study Hours Per Day
- Attendance Percentage
- Previous Examination Marks

The project uses Multiple Linear Regression to estimate student performance.

## Technologies Used

- Python
- NumPy
- Scikit-learn
- Matplotlib
- Joblib
- Streamlit
- CSV

## Machine Learning Algorithm

### Linear Regression

Linear Regression is a supervised Machine Learning algorithm used to predict continuous numerical values.

In this project, Multiple Linear Regression uses three input features:

1. Study Hours
2. Attendance
3. Previous Marks

Target variable:

- Final Examination Marks

## Project Structure

student-performance-prediction/
|
|-- dataset.csv
|-- read_dataset.py
|-- train_model.py
|-- test_saved_model.py
|-- student_model.pkl
|-- app.py
|-- README.md

## Features

- Student performance prediction
- Multiple input features
- Trained Linear Regression model
- Prediction history
- Study hours vs predicted marks visualization
- Predicted marks comparison chart
- Interactive Streamlit interface

## How to Run the Project

### 1. Clone the repository

git clone YOUR_GITHUB_REPOSITORY_URL

### 2. Open the project folder

cd student-performance-prediction

### 3. Install required libraries

pip install numpy scikit-learn matplotlib joblib streamlit

### 4. Train the model

py -3.14 train_model.py

### 5. Run the application

py -3.14 -m streamlit run app.py

## Dataset Information

The project currently uses a small illustrative dataset containing 12 student records.

The dataset is intended for learning and demonstration purposes. It is not verified real-world student data.

## Future Improvements

- Compare Linear Regression with Decision Tree and Random Forest.
- Use a larger, representative student dataset.
- Improve model evaluation.
- Add more visualizations.
- Store prediction history permanently.

## Author

K Sanjay

B.Tech - Computer Science and Engineering

## Disclaimer

Predictions are educational estimates and should not be used as the sole basis for academic decisions.
