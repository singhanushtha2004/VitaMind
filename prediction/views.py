
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.db.models import Count
from django.conf import settings

from .models import Prediction
from .disease_data import DISEASE_INFO

import os
import re
import joblib
import pandas as pd


# ==============================
# LOAD ML FILES
# ==============================

MODEL_PATH = os.path.join(
    settings.BASE_DIR,
    "disease_model.pkl"
)

ENCODER_PATH = os.path.join(
    settings.BASE_DIR,
    "label_encoder.pkl"
)

try:
    model = joblib.load(MODEL_PATH)
    label_encoder = joblib.load(ENCODER_PATH)

except Exception:
    model = None
    label_encoder = None


# ==============================
# DISEASE INFORMATION MATCHING
# ==============================

def normalize_disease_name(name):

    name = str(name).strip().lower()

    # Remove text inside brackets at the beginning
    name = re.sub(
        r"^\([^)]*\)\s*",
        "",
        name
    )

    # Correct common spelling variation
    name = name.replace(
        "paroymsal",
        "paroxysmal"
    )

    # Remove punctuation
    name = re.sub(
        r"[^a-z0-9]+",
        " ",
        name
    )

    return name.strip()


def get_disease_info(disease):

    # Exact matching
    if disease in DISEASE_INFO:
        return DISEASE_INFO[disease]

    # Normalized matching
    normalized_disease = normalize_disease_name(
        disease
    )

    for disease_name, information in DISEASE_INFO.items():

        normalized_key = normalize_disease_name(
            disease_name
        )

        if normalized_key == normalized_disease:
            return information

    # Information not found
    return {
        "description": (
            "Information about this condition "
            "is currently being prepared."
        ),
        "causes": [],
        "precautions": [],
        "lifestyle": (
            "Maintain a healthy lifestyle and consult "
            "a qualified healthcare professional."
        )
    }


# ==============================
# SYMPTOMS
# ==============================

if model is not None and hasattr(
    model,
    "feature_names_in_"
):

    SYMPTOMS = list(
        model.feature_names_in_
    )

else:
    SYMPTOMS = []


# ==============================
# DISEASE PREDICTION
# ==============================

def predict(request):

    if request.method == "POST":

        selected_symptoms = request.POST.getlist(
            "symptoms"
        )

        # No symptoms selected
        if not selected_symptoms:

            return render(
                request,
                "prediction/predict.html",
                {
                    "symptoms": SYMPTOMS,
                    "error": (
                        "Please select at least one symptom."
                    )
                }
            )

        # ML model unavailable
        if model is None or label_encoder is None:

            return render(
                request,
                "prediction/predict.html",
                {
                    "symptoms": SYMPTOMS,
                    "error": (
                        "AI model files could not be loaded."
                    )
                }
            )

        # ==============================
        # CREATE INPUT DATA
        # ==============================

        input_data = pd.DataFrame(
            [[
                1 if symptom in selected_symptoms else 0
                for symptom in SYMPTOMS
            ]],
            columns=SYMPTOMS
        )

        try:

            # ==============================
            # PREDICT DISEASE
            # ==============================

            prediction_value = model.predict(
                input_data
            )[0]

            disease = label_encoder.inverse_transform(
                [prediction_value]
            )[0]

            # ==============================
            # CONFIDENCE SCORE
            # ==============================

            confidence = None

            if hasattr(model, "predict_proba"):

                probabilities = model.predict_proba(
                    input_data
                )[0]

                confidence = round(
                    max(probabilities) * 100,
                    2
                )

            # ==============================
            # GET DISEASE INFORMATION
            # ==============================

            disease_info = get_disease_info(
                disease
            )

            # ==============================
            # SAVE PREDICTION
            # ==============================

            if request.user.is_authenticated:

                Prediction.objects.create(
                    user=request.user,
                    predicted_disease=disease
                )

            # ==============================
            # SHOW RESULT PAGE
            # ==============================

            return render(
                request,
                "prediction/result.html",
                {
                    "disease": disease,
                    "confidence": confidence,
                    "selected_symptoms": selected_symptoms,
                    "disease_info": disease_info
                }
            )

        except Exception as e:

            return render(
                request,
                "prediction/predict.html",
                {
                    "symptoms": SYMPTOMS,
                    "error": (
                        f"Prediction error: {str(e)}"
                    )
                }
            )

    # ==============================
    # PREDICTION PAGE
    # ==============================

    return render(
        request,
        "prediction/predict.html",
        {
            "symptoms": SYMPTOMS
        }
    )


# ==============================
# PREDICTION HISTORY
# ==============================

@login_required
def history(request):

    predictions = Prediction.objects.filter(
        user=request.user
    ).order_by("-created_at")

    return render(
        request,
        "prediction/history.html",
        {
            "predictions": predictions
        }
    )


# ==============================
# INDIVIDUAL PREDICTION REPORT
# ==============================

@login_required
def prediction_detail(request, prediction_id):

    prediction = get_object_or_404(
        Prediction,
        id=prediction_id,
        user=request.user
    )

    disease = prediction.predicted_disease

    # Get disease information from disease_data.py
    disease_info = get_disease_info(
        disease
    )

    return render(
        request,
        "prediction/detail.html",
        {
            "prediction": prediction,
            "disease": disease,
            "disease_info": disease_info
        }
    )


# ==============================
# REPORTS PAGE
# ==============================

@login_required
def reports(request):

    predictions = Prediction.objects.filter(
        user=request.user
    ).order_by("-created_at")

    return render(
        request,
        "prediction/reports.html",
        {
            "predictions": predictions
        }
    )


# ==============================
# ANALYTICS DASHBOARD
# ==============================

@login_required
def analytics(request):

    predictions = Prediction.objects.filter(
        user=request.user
    )

    total_predictions = predictions.count()

    disease_counts = (
        predictions
        .values("predicted_disease")
        .annotate(total=Count("id"))
        .order_by("-total")
    )

    unique_diseases = disease_counts.count()

    recent_predictions = predictions.order_by(
        "-created_at"
    )[:5]

    return render(
        request,
        "prediction/analytics.html",
        {
            "total_predictions": total_predictions,
            "unique_diseases": unique_diseases,
            "disease_counts": disease_counts,
            "recent_predictions": recent_predictions
        }
    )
