from django import forms


class PredictionForm(forms.Form):

    symptoms = forms.MultipleChoiceField(
        choices=[
            ("itching", "Itching"),
            ("skin_rash", "Skin Rash"),
            ("nodal_skin_eruptions", "Nodal Skin Eruptions"),
            ("continuous_sneezing", "Continuous Sneezing"),
            ("shivering", "Shivering"),
            ("stomach_pain", "Stomach Pain"),
            ("acidity", "Acidity"),
            ("vomiting", "Vomiting"),
            ("cough", "Cough"),
            ("headache", "Headache"),
            ("fatigue", "Fatigue"),
            ("high_fever", "High Fever"),
            ("joint_pain", "Joint Pain"),
            ("dizziness", "Dizziness"),
            ("weight_loss", "Weight Loss"),
            ("restlessness", "Restlessness"),
        ],
        widget=forms.CheckboxSelectMultiple,
        required=True
    )