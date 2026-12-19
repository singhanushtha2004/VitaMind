import joblib
import os
import pandas as pd

# Machine Learning Libraries
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score
from sklearn.ensemble import RandomForestClassifier
from sklearn.naive_bayes import GaussianNB


# Load Dataset

data = pd.read_csv("dataset/Training.csv")

print("=" * 60)
print("VitaMind AI Training")
print("=" * 60)



# Features (Symptoms)
X = data.drop("prognosis", axis=1)



# Labels (Disease)

y = data["prognosis"]

print("\nFeatures Shape:")
print(X.shape)

print("\nLabels Shape:")
print(y.shape)

print("\nFirst Five Diseases:")
print(y.head())



# Convert Disease Names into Numbers

encoder = LabelEncoder()
y = encoder.fit_transform(y)

print("\nEncoded Labels:")
print(y[:10])



# Split Dataset

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("\nTraining Data Shape:")
print(X_train.shape)

print("\nTesting Data Shape:")
print(X_test.shape)



# Train Decision Tree Model

decision_tree = DecisionTreeClassifier(random_state=42)
decision_tree.fit(X_train, y_train)
print("\nDecision Tree Model Trained Successfully!")




# Random Forest

random_forest = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

random_forest.fit(X_train, y_train)

rf_prediction = random_forest.predict(X_test)

rf_accuracy = accuracy_score(y_test, rf_prediction)

print("\nRandom Forest Accuracy:")
print(round(rf_accuracy * 100, 2), "%")



# Prediction

y_pred = decision_tree.predict(X_test)
print("\nPrediction Completed!")




# Accuracy

accuracy = accuracy_score(y_test, y_pred)

print("\nDecision Tree Accuracy:")
print(round(accuracy * 100, 2), "%")




# Naive Bayes

naive_bayes = GaussianNB()

naive_bayes.fit(X_train, y_train)

nb_prediction = naive_bayes.predict(X_test)

nb_accuracy = accuracy_score(y_test, nb_prediction)

print("\nNaive Bayes Accuracy:")
print(round(nb_accuracy * 100, 2), "%")




print("\n" + "=" * 50)
print("Model Comparison")
print("=" * 50)

print(f"Decision Tree : {round(accuracy * 100,2)} %")
print(f"Random Forest : {round(rf_accuracy * 100,2)} %")
print(f"Naive Bayes   : {round(nb_accuracy * 100,2)} %")



# Save Models

joblib.dump(decision_tree, "ml_models/decision_tree.pkl")
joblib.dump(random_forest, "ml_models/random_forest.pkl")
joblib.dump(naive_bayes, "ml_models/naive_bayes.pkl")
joblib.dump(encoder, "ml_models/label_encoder.pkl")

print("\nModels Saved Successfully!")

print("\nSaving trained model...")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

joblib.dump(random_forest, os.path.join(BASE_DIR, "disease_model.pkl"))
joblib.dump(encoder, os.path.join(BASE_DIR, "label_encoder.pkl"))

print("Model Saved Successfully!")