from flask import Flask, request, render_template
from pymongo import MongoClient
import pandas as pd
from sklearn.linear_model import LinearRegression

app = Flask(__name__)

# MongoDB connection
client = MongoClient("mongodb://localhost:27017/")
db = client["ml_database"]
collection = db["student_data"]

# Home page
@app.route("/")
def home():
    return render_template("form.html")

# Store data in MongoDB
@app.route("/submit", methods=["POST"])
def submit():
    hours = float(request.form["hours"])
    score = float(request.form["score"])

    collection.insert_one({
        "hours": hours,
        "score": score
    })

    return "Data stored successfully!"

# Train ML model
@app.route("/train")
def train_model():
    data = list(collection.find({}, {"_id": 0}))

    df = pd.DataFrame(data)

    X = df[["hours"]]
    y = df["score"]

    model = LinearRegression()
    model.fit(X, y)

    prediction = model.predict([[5]])

    return f"Prediction for 5 hours study = {prediction[0]}"

if __name__ == "__main__":
    app.run(debug=True)