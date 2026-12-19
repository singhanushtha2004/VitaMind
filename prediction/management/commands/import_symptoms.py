import pandas as pd

from django.core.management.base import BaseCommand
from prediction.models import Symptom


class Command(BaseCommand):
    help = "Import symptoms from Training.csv"

    def handle(self, *args, **kwargs):

        df = pd.read_csv("dataset/Training.csv")
        symptoms = df.columns[:-1]
        count = 0

        for symptom in symptoms:
            Symptom.objects.get_or_create(
                name=symptom.replace("_", " ").title()
            )

            count += 1
        self.stdout.write(
            self.style.SUCCESS(
                f"{count} symptoms imported successfully!"
            )
        )