import joblib
import numpy as np

model = joblib.load("models/election_model.pkl")

print("=== Election Winner Prediction ===")

candidate_age = int(input('Candidate Age: '))
party_popularity = int(input("Party Popularity (0-100)"))
social_media_followers = int(input("Social Media Followers:"))
previous_wins = int(input("Previous Wins:"))
campaign_budget = int(input("Campaign Budget: "))

input_data = np.array([
    [
        candidate_age,
        party_popularity,
        social_media_followers,
        party_popularity,
        campaign_budget
    ]
])

prediction = model.predict(input_data)

if prediction[0] == 1:
    print("Prediction: Candidate is likely to Win the election.")
else:
    print("Prediction: Candidate is likely to Lose the election.")