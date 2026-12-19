
from django.urls import path
from . import views

urlpatterns = [
    # AI Prediction
    path(
        "",
        views.predict,
        name="predict"
    ),

    # Prediction History
    path(
        "history/",
        views.history,
        name="history"
    ),

    # Individual Prediction Report
    path(
        "history/<int:prediction_id>/",
        views.prediction_detail,
        name="prediction_detail"
    ),

    # Reports Page
    path(
        "reports/",
        views.reports,
        name="reports"
    ),

    # Analytics Dashboard
    path(
        "analytics/",
        views.analytics,
        name="analytics"
    ),
]
