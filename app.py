
import streamlit as st
import joblib
import matplotlib.pyplot as plt


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Student Performance Predictor",
    page_icon="🎓",
    layout="wide"
)


# ==========================================
# 2. LOAD TRAINED MACHINE LEARNING MODEL
# ==========================================

model = joblib.load("student_model.pkl")


# ==========================================
# 3. INITIALIZE SESSION HISTORY
# ==========================================

if "history" not in st.session_state:
    st.session_state.history = []


# ==========================================
# 4. APPLICATION TITLE
# ==========================================

st.title("🎓 Student Performance Prediction System")

st.markdown(
    """
    ### Predict Student Academic Performance Using Machine Learning

    Enter student information below to estimate final examination marks.
    """
)

st.divider()


# ==========================================
# 5. STUDENT INPUT SECTION
# ==========================================

st.header("📝 Student Information")

col1, col2, col3 = st.columns(3)

with col1:
    study_hours = st.number_input(
        "Study Hours Per Day",
        min_value=0.0,
        max_value=24.0,
        value=5.0,
        step=0.5
    )

with col2:
    attendance = st.number_input(
        "Attendance Percentage",
        min_value=0.0,
        max_value=100.0,
        value=80.0,
        step=1.0
    )

with col3:
    previous_marks = st.number_input(
        "Previous Examination Marks",
        min_value=0.0,
        max_value=100.0,
        value=65.0,
        step=1.0
    )


# ==========================================
# 6. PREDICTION SECTION
# ==========================================

st.divider()

if st.button("🔮 Predict Final Marks", type="primary"):

    # Prepare input for the ML model
    new_student = [[
        study_hours,
        attendance,
        previous_marks
    ]]

    # Generate prediction
    prediction = model.predict(new_student)[0]

    # Keep displayed marks within 0–100
    prediction = max(0, min(100, prediction))

    # Store prediction in session history
    st.session_state.history.append({
        "Study Hours": study_hours,
        "Attendance": attendance,
        "Previous Marks": previous_marks,
        "Predicted Marks": round(prediction, 2)
    })

    # Display result
    st.subheader("📊 Prediction Result")

    st.metric(
        label="Predicted Final Marks",
        value=f"{prediction:.2f} / 100"
    )

    st.success("Prediction generated successfully!")

    st.info(
        "Prediction generated using a trained Linear Regression model."
    )


# ==========================================
# 7. PREDICTION HISTORY
# ==========================================

st.divider()

st.header("📋 Prediction History")

if st.session_state.history:

    st.write(
        "Total Predictions:",
        len(st.session_state.history)
    )

    for index, record in enumerate(
        st.session_state.history,
        start=1
    ):

        st.write(f"### Student {index}")

        col1, col2 = st.columns(2)

        with col1:
            st.write("Study Hours:", record["Study Hours"])
            st.write("Attendance:", record["Attendance"])

        with col2:
            st.write("Previous Marks:", record["Previous Marks"])
            st.write("Predicted Marks:", record["Predicted Marks"])

        st.divider()

    if st.button("🗑️ Clear Prediction History"):
        st.session_state.history = []
        st.rerun()

else:
    st.write("No predictions made yet.")


# ==========================================
# 8. DATA VISUALIZATION
# ==========================================

st.divider()

st.header("📈 Student Performance Visualization")

if st.session_state.history:

    # Extract study hours
    study_hours_list = [
        record["Study Hours"]
        for record in st.session_state.history
    ]

    # Extract predicted marks
    predicted_marks_list = [
        record["Predicted Marks"]
        for record in st.session_state.history
    ]


    # --------------------------------------
    # GRAPH 1: STUDY HOURS VS PREDICTED MARKS
    # --------------------------------------

    st.subheader("Study Hours vs Predicted Marks")

    fig1, ax1 = plt.subplots()

    ax1.scatter(
        study_hours_list,
        predicted_marks_list
    )

    ax1.set_xlabel("Study Hours Per Day")
    ax1.set_ylabel("Predicted Marks")

    ax1.set_title("Study Hours vs Predicted Marks")

    ax1.grid(True)

    st.pyplot(fig1)

    plt.close(fig1)


    # --------------------------------------
    # GRAPH 2: PREDICTION HISTORY
    # --------------------------------------

    st.subheader("Predicted Marks Comparison")

    student_numbers = list(
        range(1, len(predicted_marks_list) + 1)
    )

    fig2, ax2 = plt.subplots()

    ax2.bar(
        student_numbers,
        predicted_marks_list
    )

    ax2.set_xlabel("Student Number")
    ax2.set_ylabel("Predicted Marks")

    ax2.set_title("Predicted Marks of Students")

    ax2.set_ylim(0, 100)

    st.pyplot(fig2)

    plt.close(fig2)

else:

    st.write("Make predictions to display performance graphs.")


# ==========================================
# 9. FOOTER
# ==========================================

st.divider()

st.caption(
    "Student Performance Prediction System | "
    "Built using Python, Scikit-learn, Matplotlib and Streamlit"
)

st.caption(
    "Educational demonstration using a small illustrative dataset. "
    "Predictions are not validated real-world assessments."
)
