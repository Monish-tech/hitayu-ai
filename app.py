from flask import Flask, render_template, request
import pickle

app = Flask(__name__)

model = pickle.load(open("model.pkl", "rb"))

medicine_dict = {
    "Flu": "Paracetamol",
    "Cold": "Cetirizine",
    "Malaria": "Doctor Consultation",
    "Migraine": "Ibuprofen",
    "Diabetes": "Metformin",
    "Viral Fever": "Paracetamol",
    "Allergy": "Antihistamine"
}

@app.route("/", methods=["GET", "POST"])
def home():

    prediction = ""
    medicine = ""

    if request.method == "POST":

        fever = int(request.form["fever"])
        cough = int(request.form["cough"])
        headache = int(request.form["headache"])
        fatigue = int(request.form["fatigue"])

        result = model.predict([[fever, cough, headache, fatigue]])

        prediction = result[0]

        medicine = medicine_dict.get(prediction)

    return render_template(
        "index.html",
        prediction=prediction,
        medicine=medicine
    )

import os

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)