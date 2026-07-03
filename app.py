from flask import Flask, render_template, request
import pickle
import pandas as pd

app = Flask(__name__)

# Load trained model
with open("model/house_price_model.pkl", "rb") as file:
    model = pickle.load(file)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    try:
        OverallQual = int(request.form["OverallQual"])
        GrLivArea = int(request.form["GrLivArea"])
        GarageCars = int(request.form["GarageCars"])
        GarageArea = int(request.form["GarageArea"])
        TotalBsmtSF = int(request.form["TotalBsmtSF"])
        FullBath = int(request.form["FullBath"])
        YearBuilt = int(request.form["YearBuilt"])

    except ValueError:
        return render_template(
            "index.html",
            prediction_text="❌ Please enter valid numbers."
        )

    # Server-side Validation
    if not (1 <= OverallQual <= 10):
        return render_template(
            "index.html",
            prediction_text="❌ Overall Quality must be between 1 and 10."
        )

    if GrLivArea < 100:
        return render_template(
            "index.html",
            prediction_text="❌ Living Area must be at least 100 sq ft."
        )

    if not (0 <= GarageCars <= 5):
        return render_template(
            "index.html",
            prediction_text="❌ Garage Cars must be between 0 and 5."
        )

    if GarageArea < 0:
        return render_template(
            "index.html",
            prediction_text="❌ Garage Area cannot be negative."
        )

    if TotalBsmtSF < 0:
        return render_template(
            "index.html",
            prediction_text="❌ Basement Area cannot be negative."
        )

    if not (0 <= FullBath <= 10):
        return render_template(
            "index.html",
            prediction_text="❌ Full Bathrooms must be between 0 and 10."
        )

    if not (1800 <= YearBuilt <= 2026):
        return render_template(
            "index.html",
            prediction_text="❌ Enter a valid Year Built."
        )

    # Create DataFrame
    new_house = pd.DataFrame({
        "OverallQual": [OverallQual],
        "GrLivArea": [GrLivArea],
        "GarageCars": [GarageCars],
        "GarageArea": [GarageArea],
        "TotalBsmtSF": [TotalBsmtSF],
        "FullBath": [FullBath],
        "YearBuilt": [YearBuilt]
    })

    prediction = model.predict(new_house)[0]

    return render_template(
        "index.html",
        prediction_text=f"🏡 Estimated House Price: ${prediction:,.2f}"
    )


if __name__ == "__main__":
    app.run(debug=True)