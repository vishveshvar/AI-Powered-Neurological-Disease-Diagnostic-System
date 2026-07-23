# 🧠 AI-Powered Neurological Disease Diagnostic System

<p align="center">

![Python](https://img.shields.io/badge/Python-3.10+-blue?style=for-the-badge&logo=python)
![Flask](https://img.shields.io/badge/Flask-Web_Framework-black?style=for-the-badge&logo=flask)
![Machine Learning](https://img.shields.io/badge/Machine-Learning-green?style=for-the-badge)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-AI-orange?style=for-the-badge&logo=scikitlearn)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5-purple?style=for-the-badge&logo=bootstrap)

</p>

---

# 📌 Project Overview

The **AI-Powered Neurological Disease Diagnostic System** is an intelligent healthcare web application that combines Machine Learning and medical data analysis to assist in the early diagnosis of neurological disorders.

The platform integrates **two independent Machine Learning models** within a unified Flask application:

- 🧠 Alzheimer's Disease Prediction
- 🧠 Brain Tumor Detection

Using patient clinical information and MRI-derived image features, the system performs real-time disease prediction and presents an intuitive diagnostic dashboard that supports healthcare professionals, researchers, and students.

The objective of the project is to demonstrate how Artificial Intelligence can assist in improving the speed, consistency, and accessibility of neurological disease screening.

---

# 🎯 Project Objectives

- Assist in early neurological disease diagnosis.
- Predict Alzheimer's disease using patient clinical data.
- Detect brain tumor presence using MRI feature analysis.
- Reduce manual diagnostic complexity through AI.
- Provide a simple and user-friendly diagnostic interface.
- Demonstrate Machine Learning integration in healthcare applications.

---

# ✨ Key Features

## 🧠 Multi-Disease Diagnosis

The application supports multiple neurological disease predictions including:

- Alzheimer's Disease Prediction
- Brain Tumor Detection

Both models are executed from a single diagnostic platform.

---

## 🤖 AI-Based Disease Prediction

The prediction engine utilizes trained Machine Learning models to generate:

- Disease Prediction
- Risk Assessment
- Diagnostic Result
- Clinical Interpretation

---

## 👨‍⚕️ Alzheimer's Disease Prediction

The Alzheimer's prediction model evaluates patient clinical metrics such as:

- Age
- Gender
- BMI
- Smoking History
- Alcohol Consumption
- Physical Activity
- Sleep Quality
- Family History
- Cognitive Assessment
- Lifestyle Indicators

The model predicts:

- Positive
- Negative

---

## 🧠 Brain Tumor Detection

The Brain Tumor prediction model analyzes MRI-derived feature metrics including:

- Image Identifier
- Mean Intensity
- Variance
- Standard Deviation
- Entropy
- Texture Features
- Structural MRI Parameters

The model predicts:

- Tumor Detected
- Tumor Not Detected

---

## 📊 Diagnostic Dashboard

The application provides:

- Multi-Disease Prediction Panel
- Diagnostic Status
- Real-Time Results
- Patient Summary
- Medical Risk Indicators
- Responsive Dashboard

---

## 🔐 Authentication System

- User Registration
- Secure Login
- Session Management
- Protected Dashboard
- Logout

---

# 🏗 System Architecture

```
                    User
                      │
                      ▼
             Flask Web Application
                      │
      ┌───────────────┼───────────────┐
      │                               │
      ▼                               ▼
 Alzheimer's Prediction        Brain Tumor Prediction
      │                               │
      ▼                               ▼
 Machine Learning Models (Scikit-Learn)
                      │
                      ▼
              Prediction Results
                      │
                      ▼
               SQLite Database
```

---

# 🤖 Machine Learning Workflow

```
Patient Clinical Data
          │
          ▼
Data Preprocessing
          │
          ▼
Feature Encoding
          │
          ▼
Machine Learning Model
          │
          ▼
Disease Prediction
          │
          ▼
Diagnostic Report
```

---

# 💻 Technology Stack

## Backend

- Python
- Flask
- SQLite

---

## Machine Learning

- Scikit-learn
- Pandas
- NumPy
- Joblib

---

## Frontend

- HTML5
- CSS3
- Bootstrap 5
- JavaScript
- Jinja2

---

# 📂 Project Structure

```
AI-Powered-Neurological-Disease-Diagnostic-System
│
├── app.py
├── requirements.txt
├── database.db
├── models
│   ├── alzheimers_model.pkl
│   ├── brain_tumor_model.pkl
│   └── encoders.pkl
│
├── static
│   ├── css
│   ├── js
│   └── images
│
├── templates
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── diagnosis.html
│   ├── result.html
│   ├── profile.html
│   └── history.html
│
└── README.md
```

---

# 📸 Application Screenshots

## 🧠 Neurological Disease Diagnostic Dashboard

A centralized dashboard that enables users to access multiple disease prediction modules, monitor diagnostic history, and manage patient information through an intuitive healthcare interface.

---

## 📋 Multi-Diagnostic Prediction Panel

The diagnostic panel allows users to enter patient clinical metrics and MRI-derived image features through structured dropdown inputs before generating AI-powered predictions.

---

## 📊 Alzheimer's Disease Prediction Result

Displays the Machine Learning prediction indicating whether Alzheimer's disease is detected along with the diagnostic status generated from patient clinical metrics.

---

## 🧠 Brain Tumor Detection Result

Displays the MRI-based Machine Learning prediction indicating the presence or absence of a brain tumor using extracted MRI feature parameters.

---

# 🚀 Installation

Clone the repository

```bash
git clone https://github.com/vishveshvar/AI-Powered-Neurological-Disease-Diagnostic-System.git
```

Navigate to project

```bash
cd AI-Powered-Neurological-Disease-Diagnostic-System
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
python app.py
```

Open your browser

```
http://127.0.0.1:5000
```

---

# 🔒 Security Features

- Secure User Authentication
- Session Management
- Protected Routes
- Password Encryption
- Input Validation
- Secure Database Storage

---

# 🎯 Applications

- Hospitals
- Neurology Clinics
- Medical Colleges
- Healthcare Research
- Disease Screening
- AI in Healthcare
- Medical Decision Support
- Clinical Research

---

# 🚀 Future Enhancements

- Deep Learning CNN Models
- MRI Image Upload
- Multi-Class Brain Tumor Classification
- Parkinson's Disease Prediction
- Stroke Risk Prediction
- PDF Diagnostic Reports
- Cloud Deployment
- REST API Integration
- Mobile Application
- Electronic Health Record (EHR) Integration

---

# 📚 Learning Outcomes

This project provided practical experience in:

- Machine Learning
- Medical Data Analysis
- Flask Web Development
- Artificial Intelligence
- Healthcare Analytics
- SQLite Database Design
- Authentication Systems
- Predictive Modeling
- Responsive Web Development
- AI Model Deployment

---

# 📈 Resume Highlights

✔ Artificial Intelligence

✔ Machine Learning

✔ Healthcare Analytics

✔ Flask Development

✔ Scikit-learn Integration

✔ SQLite Database

✔ Authentication System

✔ Bootstrap UI

✔ Predictive Analytics

✔ Medical Decision Support

---

# 🌟 Project Highlights

- AI-Powered Healthcare Application
- Multi-Disease Diagnostic Platform
- Alzheimer's Disease Prediction
- Brain Tumor Detection
- Machine Learning Integration
- Clinical Data Analysis
- MRI Feature-Based Diagnosis
- Real-Time Prediction Engine
- Responsive User Interface
- Production-Style Flask Architecture

---

# 👨‍💻 Developed By

**Vishveshvar K**

Computer Science Engineering Student

Passionate about Artificial Intelligence, Machine Learning, Healthcare Technology, Full Stack Development, and Building Intelligent Software Solutions.

---

## ⭐ Support

If you found this project useful, consider giving this repository a ⭐ on GitHub. Your support helps motivate further development and improvements!
