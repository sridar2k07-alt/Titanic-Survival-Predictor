import streamlit as st
import joblib
import pandas as pd

FEATURES = ["pclass", "sex", "age", "fare"]

@st.cache_resource
def load_model():
    return joblib.load("model.joblib")

st.title("Titanic Survival Predictor")

st.write("Predict the chance of survival of a Titanic passenger.")

pclass = st.selectbox("Passenger Class", [1, 2, 3])
sex = st.radio("Gender", ["Female", "Male"])
age = st.slider("Age", 1, 80, 30)
fare = st.slider("Ticket Fare", 0, 500, 30)

if st.button("Predict"):
    try:
        model = load_model()

        row = pd.DataFrame(
            [[pclass, 1 if sex == "Female" else 0, age, fare]],
            columns=FEATURES
        )

        chance = model.predict_proba(row)[0][1]

        st.metric("Survival Probability", f"{chance:.0%}")

    except FileNotFoundError:
        st.error("model.joblib file is missing. Please add it to this folder.")

st.caption("Educational project using the Titanic dataset.")