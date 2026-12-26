# Titanic Survival Predictor 🚢

An interactive Machine Learning web application built using Python and Streamlit to predict the survival probability of Titanic passengers.

## Project Overview
This project uses a Decision Tree Classifier trained on the Titanic dataset to estimate passenger survival probability based on passenger details.

## Features
- Passenger Class selection
- Gender selection
- Age input
- Ticket Fare input
- Survival probability prediction
- Interactive Streamlit interface

## Technologies Used
- Python
- Pandas
- Scikit-learn
- Streamlit
- Joblib

## Machine Learning Model
- Algorithm: Decision Tree Classifier
- Maximum Depth: 4
- Random State: 42
- Dataset: Seaborn Titanic Dataset

## Project Files
- `app.py` – Streamlit application
- `model.joblib` – Trained Machine Learning model
- `requirements.txt` – Required Python libraries

## Run Locally

```bash
pip install -r requirements.txt
python -m streamlit run app.py
```

## Live Demo
[Open Titanic Survival Predictor](https://titanic-survival-predictor-dsnf5dd2d4cadzyidlqfb4.streamlit.app/)

## Disclaimer
This project is for educational purposes only. Predictions are based on historical Titanic passenger data and should not be treated as real-world advice.
