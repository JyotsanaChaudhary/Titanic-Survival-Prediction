from flask import Flask, render_template, request
import joblib
import pandas as pd

app = Flask(__name__)

# ===========================
# Load Trained Model
# ===========================

model = joblib.load("titanic_model.pkl")

# ===========================
# Load Dataset
# ===========================

df = pd.read_csv("Titanic-Dataset.csv")

# ===========================
# Chart Data
# ===========================

survived = int(df["Survived"].sum())

not_survived = int(len(df) - survived)

class_survival = (
    df.groupby("Pclass")["Survived"]
      .mean()
      .mul(100)
      .round(1)
      .tolist()
)

# ===========================
# Home Page
# ===========================

@app.route("/")
def home():

    return render_template(
        "index.html",
        prediction=None,
        confidence=0,
        survived=survived,
        not_survived=not_survived,
        class_survival=class_survival
    )

# ===========================
# Prediction
# ===========================

@app.route("/predict", methods=["POST"])
def predict():

    age = float(request.form["Age"])
    sex = int(request.form["Sex"])
    pclass = int(request.form["Pclass"])
    fare = float(request.form["Fare"])

    sibsp = int(request.form["SibSp"])
    parch = int(request.form["Parch"])
    embarked = int(request.form["Embarked"])

    gender = "Male" if sex == 1 else "Female"

    classes = {
    1: "First Class",
    2: "Second Class",
    3: "Third Class"
}

    ports = {
    0: "Cherbourg",
    1: "Queenstown",
    2: "Southampton"
}
    
    # if age < 0 or fare < 0 or sibsp < 0 or parch < 0:
    #     return render_template(
    #         "index.html",
    #         prediction="Invalid input! Please enter valid values.",
    #         confidence=0,
    #         survived=survived,
    #         not_survived=not_survived,
    #         class_survival=class_survival
    #     )

    input_data = pd.DataFrame(
    [[pclass, sex, age, sibsp, parch, fare, embarked]],
    columns=[
        "Pclass",
        "Sex",
        "Age",
        "SibSp",
        "Parch",
        "Fare",
        "Embarked"
    ]
)
    prediction = model.predict(input_data)

    probability = model.predict_proba(input_data)

    confidence = round(max(probability[0]) * 100, 2)

    if prediction[0] == 1:
        result = "Passenger is likely to Survive"
    else:
        result = "Passenger is likely to NOT Survive"

    return render_template(
    "index.html",
    prediction=result,
    confidence=confidence,

    age=age,
    gender=gender,
    passenger_class=classes[pclass],
    fare=fare,
    embarked_port=ports[embarked],

    survived=survived,
    not_survived=not_survived,
    class_survival=class_survival
)
# ===========================
# Run App
# ===========================

if __name__ == "__main__":
    app.run(debug=True)