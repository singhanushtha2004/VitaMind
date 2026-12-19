from django.urls import path
from . import views

urlpatterns = [
    path(
        "download/<int:prediction_id>/",
        views.generate_report,
        name="download_report"
    ),
]