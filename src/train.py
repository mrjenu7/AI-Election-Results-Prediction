import joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

from preprocess import load_data, preprocess_data

path = "data/election_data.csv"
df = load_data(path)

X_train, X_test, y_train, y_test = preprocess_data(df)

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)
print(f"Model accuracy: {accuracy*100:.2f}%")

joblib.dump(model, "models/election_model.pkl")
print("Model saved successfully!")