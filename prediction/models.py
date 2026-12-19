from django.db import models
from django.db import models
from django.contrib.auth.models import User


class Prediction(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )

    symptoms = models.TextField()
    predicted_disease = models.CharField(max_length=150)
    confidence = models.FloatField(default=0)
    symptoms = models.TextField()
    prediction_date = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-prediction_date"]

    def __str__(self):
        return self.predicted_disease

    from django.db import models
from django.contrib.auth.models import User


class Prediction(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )

    symptoms = models.TextField()
    predicted_disease = models.CharField(max_length=200)
    confidence = models.FloatField(default=0)
    prediction_date = models.DateTimeField(auto_now_add=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-prediction_date"]

    def __str__(self):
        return self.predicted_disease


class Symptom(models.Model):
    name = models.CharField(max_length=100, unique=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name