# VitaMind
AI-Powered Healthcare Prediction System
# 🏥 VitaMind – AI-Powered Healthcare Prediction System

**Predict Diseases Before They Become Serious**

VitaMind is an AI-powered healthcare web application developed using Python, Django, and Machine Learning. It helps users identify possible diseases based on their selected symptoms and provides relevant disease information, precautions, causes, and lifestyle recommendations.

The main objective of VitaMind is to make preliminary health information more accessible through an intelligent and user-friendly platform.

---

## 🚀 Project Overview

VitaMind uses machine-learning algorithms to analyze user-selected symptoms and predict the most likely disease.

The application provides a simple interface where users can:
- Register and log in securely.
- Select symptoms from the available list.
- Get an AI-based disease prediction.
- View prediction confidence scores.
- Explore disease descriptions, causes, and precautions.
- View their previous prediction history.
- Access analytics and health-related information.

---

## ✨ Key Features

### 1. User Authentication
- User registration and login.
- Secure password handling through Django authentication.
- Logout functionality.

### 2. AI-Based Disease Prediction
- Symptom-based disease prediction.
- Machine-learning model integration.
- Prediction results with confidence scores.

### 3. Disease Information
- Disease descriptions.
- Possible causes.
- Precautions and preventive measures.
- Lifestyle recommendations.

### 4. Prediction History
- Stores previous predictions for logged-in users.
- Allows users to review their prediction history.
- Provides access to individual prediction details.

### 5. Analytics Dashboard
- Displays prediction-related information.
- Helps users understand their prediction activity.

### 6. User-Friendly Interface
- Responsive web interface.
- Clean and modern healthcare-themed design.
- Easy navigation between different modules.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Django | Backend web framework |
| HTML5 | Webpage structure |
| CSS3 | Styling and layout |
| Bootstrap 5 | Responsive UI |
| JavaScript | Frontend interactions |
| SQLite | Database |
| Scikit-learn | Machine Learning |
| Pandas | Dataset processing |
| NumPy | Numerical operations |
| Joblib | Saving and loading ML models |

---

## 🤖 Machine Learning Algorithms

The project explores the following machine-learning algorithms:

1. **Decision Tree Classifier:** Uses decision rules to classify diseases based on symptoms.
2. **Random Forest Classifier:** Combines multiple decision trees to improve prediction stability and performance.
3. **Gaussian Naive Bayes:** Uses probability-based classification to predict possible diseases.

The trained model is saved using Joblib and integrated into the Django application.

**Dataset:** Training.csv

**Target Column:** prognosis

---

## 📂 Project Structure

```text
VitaMind/
│
├── accounts/
│   └── User authentication
│
├── analytics_app/
│   └── Analytics functionality
│
├── chatbot/
│   └── Chatbot module
│
├── core/
│   └── Django project settings
│
├── dashboard/
│   └── Dashboard functionality
│
├── prediction/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── disease_data.py
│
├── reports/
│   └── Reports functionality
│
├── dataset/
│   └── Training.csv
│
├── static/
│   ├── css/
│   ├── images/
│   └── js/
│
├── templates/
│   └── HTML templates
│
├── manage.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## ⚙️ Installation and Setup

Follow these steps to run VitaMind locally.

### Step 1: Clone the Repository

```bash
git clone https://github.com/singhanushtha2004/VitaMind.git
```

### Step 2: Navigate to the Project Folder

```bash
cd VitaMind
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Virtual Environment

**Windows PowerShell:**

```bash
venv\Scripts\Activate
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Apply Database Migrations

```bash
python manage.py migrate
```

### Step 7: Start the Development Server

```bash
python manage.py runserver
```

### Step 8: Open the Application

Visit:

```text
http://127.0.0.1:8000/
```

---

## 📊 Machine Learning Workflow

1. Collect and load the symptom dataset.
2. Preprocess the dataset.
3. Separate input features and target labels.
4. Split the dataset into training and testing sets.
5. Train the machine-learning algorithms.
6. Evaluate model performance.
7. Save the trained model using Joblib.
8. Integrate the model with the Django backend.
9. Accept user-selected symptoms and generate predictions.
10. Display the prediction and related disease information.

---

## 🎯 Project Objectives

- To develop an AI-powered healthcare prediction platform.
- To apply machine learning in preliminary disease prediction.
- To provide accessible disease-related information.
- To maintain users' previous prediction records.
- To create a simple and user-friendly healthcare interface.

---

## 🔮 Future Enhancements

- Integration with a medical chatbot.
- Multilingual support.
- PDF health report generation.
- Improved machine-learning models.
- Doctor consultation integration.
- Additional healthcare analytics.
- Deployment on a cloud platform.

---

## 👩‍💻 Developed By

**Anushtha Singh**

B.Tech – Information Technology

Institute of Engineering, IPS Academy, Indore

**Project Name:** VitaMind

**Project Type:** Final Year Major Project

---

## ❤️ Acknowledgement

We would like to express our gratitude to our faculty members and mentors for their guidance and support throughout the development of this project.

---

## ⚠️ Disclaimer

VitaMind is an educational and informational project. Its machine-learning predictions are not medical diagnoses and should not replace professional medical advice, diagnosis, or treatment. Always consult a qualified healthcare professional for medical concerns.

---

⭐ If you find this project interesting, consider giving this repository a star!
