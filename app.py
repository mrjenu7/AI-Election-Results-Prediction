import streamlit as st
import numpy as np
import joblib

model = joblib.load("models/selection_model.pkl")

st.title("AI Election Results Predictor")
st.write("Predict whether a candidate will win the election")

candidate_age = st.slider("Candidate Age", 25, 80, 45)
party_popularity = st.slider("Party Popularity", 0, 100, 70)
social_media_followers = st.number_input("Social Media Followers", value=300000)
previous_wins = st.slider("Previous wins", 0, 10, 1)
campaign_budget = st.number_input("Campaign Budget", value=500000)

if st.button("Predict Result"):
    input_data = np.array([[
        candidate_age, 
        party_popularity,
        social_media_followers,
        previous_wins,
        campaign_budget
    ]])

    prediction = model.predict(input_data)

    if prediction[0] == 1:
        st.success("Candidate is likely to Win the election.")
    else:
        st.error("Candidate is likely to Lose the election.")