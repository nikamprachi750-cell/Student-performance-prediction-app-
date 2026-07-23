import streamlit as st
import pandas as pd
import joblib

# -------------------------------
# Page Configuration
# -------------------------------
st.set_page_config(
    page_title="Student Performance Prediction",
    page_icon="🎓",
    layout="wide"
)

# -------------------------------
# Load Model
# -------------------------------
model = joblib.load("model.pkl")
columns = joblib.load("columns.pkl")

# -------------------------------
# Title
# -------------------------------
st.title("🎓 Student Performance Prediction")
st.write("Predict the Math Score of a Student")

st.sidebar.header("Enter Student Details")

# -------------------------------
# Inputs
# -------------------------------
gender = st.sidebar.selectbox(
    "Gender",
    ["female", "male"]
)

race = st.sidebar.selectbox(
    "Race/Ethnicity",
    ["group A", "group B", "group C", "group D", "group E"]
)

education = st.sidebar.selectbox(
    "Parental Level of Education",
    [
        "associate's degree",
        "bachelor's degree",
        "high school",
        "master's degree",
        "some college",
        "some high school"
    ]
)

lunch = st.sidebar.selectbox(
    "Lunch",
    ["free/reduced", "standard"]
)

test = st.sidebar.selectbox(
    "Test Preparation Course",
    ["completed", "none"]
)

reading = st.sidebar.slider(
    "Reading Score",
    0,
    100,
    50
)

writing = st.sidebar.slider(
    "Writing Score",
    0,
    100,
    50
)

# -------------------------------
# Predict Button
# -------------------------------
if st.button("Predict Math Score"):

    input_dict = {}

    # Initialize all columns with 0
    for col in columns:
        input_dict[col] = 0

    # Numerical Inputs
    input_dict["reading score"] = reading
    input_dict["writing score"] = writing

    # Gender
    input_dict[f"gender_{gender}"] = 1

    # Race
    input_dict[f"race/ethnicity_{race}"] = 1

    # Parent Education
    input_dict[f"parental level of education_{education}"] = 1

    # Lunch
    input_dict[f"lunch_{lunch}"] = 1

    # Test Preparation
    input_dict[f"test preparation course_{test}"] = 1

    # DataFrame
    input_df = pd.DataFrame([input_dict])

    # Prediction
    prediction = model.predict(input_df)

    st.success(f"Predicted Math Score : {prediction[0]:.2f}")

    if prediction[0] >= 90:
        st.balloons()
        st.info("🌟 Excellent Performance!")

    elif prediction[0] >= 75:
        st.info("👍 Very Good Performance!")

    elif prediction[0] >= 50:
        st.warning("🙂 Average Performance")

    else:
        st.error("📚 Needs Improvement")