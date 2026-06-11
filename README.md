# 🏥 Health Prediction Application

## 📌 Project Overview

This project is a web-based Health Prediction Application developed using Python and Flask. It predicts possible health risks based on patient blood test values such as glucose, haemoglobin, and cholesterol.

The application demonstrates the integration of Machine Learning with a web-based system to provide real-time health predictions.

---

## 🚀 Features

* ✅ Add patient details (Name, DOB, Email, Blood Test Values)
* ✅ Predict health risk using Machine Learning
* ✅ View all patient records
* ✅ Update (Edit) patient information
* ✅ Delete patient records
* ✅ Data stored using SQLite database
* ✅ Simple and user-friendly interface

---

## 🧠 Machine Learning Model

* Algorithm Used: Decision Tree Classifier
* Library: Scikit-learn
* The model is trained on sample health data and predicts whether a patient is **"Risk"** or **"Healthy"**
* The trained model is saved using `pickle` and integrated into the Flask application

---

## 🛠️ Technologies Used

* Python
* Flask (Backend Framework)
* SQLite (Database)
* HTML/CSS (Frontend)
* Scikit-learn (Machine Learning)

---

## ⚙️ How to Run the Project

1. Install required libraries:

   ```
   pip install flask scikit-learn
   ```

2. Train the model:

   ```
   python model.py
   ```

3. Run the application:

   ```
   python app.py
   ```

4. Open browser and go to:

   ```
   http://127.0.0.1:5000
   ```

---

## 📊 Functionality Demonstrated

* Full CRUD Operations (Create, Read, Update, Delete)
* Data validation (email, date, numeric inputs)
* Machine Learning prediction integration
* Backend + frontend interaction

---

## 🎯 Objective

The main objective of this project is to demonstrate:

* Practical implementation of AI/ML in real-world applications
* Backend development using Flask
* Database handling using SQLite
* Integration of ML models into web applications

---

## 👩‍💻 Author

**Saipuja Mohapatra**
B.Tech AIML Student

---

## 📎 Note

This project is developed as part of a technical assessment for a Junior AI/ML Developer role. The implementation is original and demonstrates a clear understanding of the concepts used.
