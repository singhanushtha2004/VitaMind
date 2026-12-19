import os
import joblib
import numpy as np

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

MODEL_PATH = os.path.join(BASE_DIR, "disease_model.pkl")
ENCODER_PATH = os.path.join(BASE_DIR, "label_encoder.pkl")

model = joblib.load(MODEL_PATH)
label_encoder = joblib.load(ENCODER_PATH)


def predict_disease(symptoms):
    """
    Predict disease using the trained VitaMind ML model.
    """

    # Get the feature names used by the model
    if hasattr(model, "feature_names_in_"):
        feature_names = list(model.feature_names_in_)
    else:
        raise ValueError("Model does not contain feature names.")

    # Create input vector
    input_data = [0] * len(feature_names)

    # Mark selected symptoms as 1
    for symptom in symptoms:
        symptom = symptom.strip().lower().replace(" ", "_")

        if symptom in feature_names:
            index = feature_names.index(symptom)
            input_data[index] = 1

    # Prediction
    prediction = model.predict([input_data])

    disease = label_encoder.inverse_transform(prediction)[0]

    # Confidence
    confidence = None

    if hasattr(model, "predict_proba"):
        probabilities = model.predict_proba([input_data])[0]
        confidence = round(max(probabilities) * 100, 2)

    return disease, confidence