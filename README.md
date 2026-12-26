
# 🌱 AgroSmart – Intelligent Crop Recommendation System

## 📌 Project Overview

AgroSmart is a Deep Learning-based Intelligent Crop Recommendation System that predicts suitable crops based on soil nutrients and environmental conditions.

The system uses an Artificial Neural Network (ANN) built with TensorFlow and Keras to analyze agricultural parameters and recommend the top 3 suitable crops.

It also provides crop information, interactive analytics, prediction history, model performance visualization, and downloadable PDF reports.

## 🎯 Problem Statement

Farmers need to consider soil nutrients and weather conditions when selecting crops. Choosing an unsuitable crop can affect agricultural productivity.

AgroSmart aims to provide an educational decision-support tool that analyzes soil and weather parameters to suggest potentially suitable crops.

## 🎯 Objectives

- Predict suitable crops using Deep Learning.
- Recommend the top 3 crops.
- Analyze soil and weather conditions.
- Display crop information and cultivation tips.
- Maintain prediction history.
- Generate downloadable PDF reports.
- Visualize model performance and dataset analytics.

## ✨ Key Features

1. **AI Crop Recommendation** – Predicts suitable crops using an ANN model.
2. **Top-3 Predictions** – Displays three crop suggestions with model scores.
3. **Crop Information** – Provides descriptions, growing seasons, soil information and general cultivation tips.
4. **Prediction History** – Stores previous predictions during the current session.
5. **Crop Analytics** – Displays interactive charts and dataset statistics.
6. **Model Performance** – Shows training accuracy, loss and confusion matrix.
7. **PDF Report Generation** – Downloads crop recommendations and input parameters.

## 🧠 Deep Learning Model

Algorithm: Artificial Neural Network (ANN)

Architecture:
- Input Layer: 7 features
- Hidden Layer 1: 128 neurons, ReLU
- Dropout: 0.2
- Hidden Layer 2: 64 neurons, ReLU
- Dropout: 0.2
- Hidden Layer 3: 32 neurons, ReLU
- Output Layer: 22 crop classes, Softmax

Optimizer: Adam

Loss Function: Sparse Categorical Crossentropy

## 📊 Dataset

Dataset: Crop Recommendation Dataset

- Total records: 2,200
- Crop classes: 22
- Input features: 7

Features:
- Nitrogen (N)
- Phosphorus (P)
- Potassium (K)
- Temperature
- Humidity
- Soil pH
- Rainfall

Dataset source:
https://www.kaggle.com/datasets/atharvaingle/crop-recommendation-dataset

## 🛠️ Technologies Used

- Python
- TensorFlow
- Keras
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Plotly
- ReportLab
- Matplotlib
- VS Code

## 📁 Project Structure

AgroSmart/
│
├── dataset/
│   └── Crop_recommendation.csv
│
├── models/
│   ├── agrosmart_model.keras
│   ├── scaler.pkl
│   └── label_encoder.pkl
│
├── src/
│   ├── preprocessing.py
│   ├── train_model.py
│   ├── recommend.py
│   ├── crop_info.py
│   └── pdf_report.py
│
├── dashboard/
│   └── app.py
│
├── outputs/
│   ├── cleaned_crop_data.csv
│   ├── training_history.csv
│   └── confusion_matrix.csv
│
├── requirements.txt
└── README.md

## ⚙️ Installation

### 1. Clone the repository

git clone YOUR_GITHUB_REPOSITORY_URL

### 2. Open the project folder

cd AgroSmart

### 3. Create a virtual environment

python -m venv venv

### 4. Activate the environment (Windows)

venv\Scripts\activate

### 5. Install dependencies

pip install -r requirements.txt

### 6. Train the model

python -m src.train_model

### 7. Run the application

streamlit run dashboard/app.py

Open in your browser:
http://localhost:8501

## 📈 Model Performance

Previously reported test accuracy: 97.95%

This result is based on the project's held-out test dataset. It does not guarantee equivalent accuracy under real-world agricultural conditions.

## 🚀 Future Enhancements

- Weather API integration.
- Multilingual interface.
- Location-based crop suggestions.
- Soil health analysis.
- Mobile application.
- Integration with real-time agricultural data.

## ⚠️ Disclaimer

AgroSmart is an educational prototype. Its predictions are based on a limited dataset and should not be treated as professional agricultural advice. Consult local agricultural experts and soil-testing services before making cultivation decisions.

## 👩‍💻 Project Category

Deep Learning | Machine Learning | Agriculture | AI

## 🌱 Developed for Academic Mini Project
