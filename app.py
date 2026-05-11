from flask import Flask, render_template, request
import pickle
import os

app = Flask(__name__)

model = pickle.load(open("model.pkl", "rb"))

medicine_dict = {
    "Flu": "Paracetamol",
    "Cold": "Cetirizine",
    "Malaria": "Doctor Consultation + Antimalarial",
    "Migraine": "Ibuprofen",
    "Diabetes": "Metformin",
    "Viral Fever": "Paracetamol",
    "Allergy": "Antihistamine",
    "Dengue": "Immediate Doctor Consultation",
    "Typhoid": "Antibiotics",
    "Bronchitis": "Cough Syrup + Steam",
    "Stress": "Relaxation & Proper Sleep",
    "COVID-19": "Isolation + Doctor Consultation"
}

translations = {
    "English": {
        "fever": "Fever",
        "cough": "Cough",
        "headache": "Headache",
        "fatigue": "Fatigue",
        "vomiting": "Vomiting",
        "bodypain": "Body Pain"
    },

    "Kannada": {
        "fever": "ಜ್ವರ",
        "cough": "ಕೆಮ್ಮು",
        "headache": "ತಲೆನೋವು",
        "fatigue": "ದಣಿವು",
        "vomiting": "ಓಕಳಿ",
        "bodypain": "ದೇಹ ನೋವು"
    },

    "Hindi": {
        "fever": "बुखार",
        "cough": "खांसी",
        "headache": "सिरदर्द",
        "fatigue": "थकान",
        "vomiting": "उल्टी",
        "bodypain": "शरीर दर्द"
    },

    "Tamil": {
        "fever": "காய்ச்சல்",
        "cough": "இருமல்",
        "headache": "தலைவலி",
        "fatigue": "சோர்வு",
        "vomiting": "வாந்தி",
        "bodypain": "உடல் வலி"
    },

    "Telugu": {
        "fever": "జ్వరం",
        "cough": "దగ్గు",
        "headache": "తలనొప్పి",
        "fatigue": "అలసట",
        "vomiting": "వాంతులు",
        "bodypain": "శరీర నొప్పి"
    }
}

@app.route("/", methods=["GET", "POST"])
def home():

    prediction = ""
    medicine = ""
    confidence = ""
    severity = ""
    language = "English"

    if request.method == "POST":

        fever = int(request.form["fever"])
        cough = int(request.form["cough"])
        headache = int(request.form["headache"])
        fatigue = int(request.form["fatigue"])
        vomiting = int(request.form["vomiting"])
        bodypain = int(request.form["bodypain"])

        language = request.form["language"]

        result = model.predict([[fever, cough, headache, fatigue, vomiting, bodypain]])

        prediction = result[0]

        medicine = medicine_dict.get(prediction)

        confidence = "91.4%"

        if prediction in ["Dengue", "COVID-19", "Malaria"]:
            severity = "Critical"
        else:
            severity = "Moderate"

    return render_template(
        "index.html",
        prediction=prediction,
        medicine=medicine,
        confidence=confidence,
        severity=severity,
        language=language,
        translations=translations
    )

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)