import streamlit as st
import pickle
import numpy as np
import matplotlib.pyplot as plt

# Page Config
st.set_page_config(page_title="Academic Performance Predictor", layout="wide")

# Red Black Theme
st.markdown("""
<style>
.stApp{
background-color:black;
color:white;
}
h1{
color:red;
text-align:center;
}
.stButton>button{
background-color:red;
color:white;
}
</style>
""", unsafe_allow_html=True)

# Load model
model = pickle.load(open("student_model.pkl","rb"))

st.title("Academic Performance Classification")

# Create columns
col1, col2 = st.columns(2)

# LEFT SIDE (INPUTS)
with col1:

    st.header("Enter Student Details")

    math = st.slider("Math Score",0,100,50)
    reading = st.slider("Reading Score",0,100,50)
    writing = st.slider("Writing Score",0,100,50)

    gender = st.selectbox("Gender",["Female","Male"])

    race = st.selectbox(
    "Race Group",
    ["Group A","Group B","Group C","Group D","Group E"]
    )

    lunch = st.selectbox(
    "Lunch Type",
    ["Standard","Free/Reduced"]
    )

    test = st.selectbox(
    "Test Preparation Course",
    ["None","Completed"]
    )

    parent = st.selectbox(
    "Parental Level of Education",
    [
    "High School",
    "Some High School",
    "Associate Degree",
    "Bachelor Degree",
    "Master Degree"
    ]
    )

    predict_button = st.button("Predict Performance")

# RIGHT SIDE (GRAPH)
with col2:

    st.header("Score Visualization")

    subjects = ["Math","Reading","Writing"]
    scores = [math, reading, writing]

    fig, ax = plt.subplots()

    ax.bar(subjects, scores)

    ax.set_ylim(0,100)
    ax.set_ylabel("Marks")
    ax.set_title("Student Scores")

    st.pyplot(fig)

# Prediction Logic
if predict_button:

    avg_score = (math + reading + writing)/3

    gender_male = 1 if gender=="Male" else 0

    race_B = 1 if race=="Group B" else 0
    race_C = 1 if race=="Group C" else 0
    race_D = 1 if race=="Group D" else 0
    race_E = 1 if race=="Group E" else 0

    parent_highschool = 1 if parent=="High School" else 0
    parent_some_highschool = 1 if parent=="Some High School" else 0
    parent_associate = 1 if parent=="Associate Degree" else 0
    parent_bachelor = 1 if parent=="Bachelor Degree" else 0
    parent_master = 1 if parent=="Master Degree" else 0

    lunch_standard = 1 if lunch=="Standard" else 0

    test_none = 1 if test=="None" else 0

    input_data = np.array([[

        math,
        reading,
        writing,
        avg_score,

        gender_male,

        race_B,
        race_C,
        race_D,
        race_E,

        parent_highschool,
        parent_some_highschool,
        parent_associate,
        parent_bachelor,
        parent_master,

        lunch_standard,

        test_none
    ]])

    prediction = model.predict(input_data)

    st.subheader("Prediction Result")

    if prediction[0]==1:
        st.success("Student will PASS")
    else:
        st.error("Student will FAIL")