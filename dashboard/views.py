from django.shortcuts import render
from prediction.models import Prediction


def dashboard(request):

    if request.user.is_authenticated:
        predictions = Prediction.objects.filter(
            user=request.user
        ).order_by("-prediction_date")
    else:
        predictions = Prediction.objects.none()

    total_predictions = predictions.count()

    total_diseases = predictions.values(
        "predicted_disease"
    ).distinct().count()

    reports = 0

    accuracy = "100%"

    context = {
        "predictions": predictions[:10],
        "total_predictions": total_predictions,
        "total_diseases": total_diseases,
        "accuracy": accuracy,
        "reports": reports,
    }

    return render(
        request,
        "dashboard/dashboard.html",
        context
    )