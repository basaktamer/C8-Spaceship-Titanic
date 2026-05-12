---
title: Titanic Final Pro
emoji: 🚀
colorFrom: blue
colorTo: green
sdk: streamlit
sdk_version: 1.35.0
python_version: '3.10'
app_file: app.py
pinned: false
---
# Spaceship Titanic: Binary Classification Project

## 🌌 Project Overview
This project is part of the Kaggle "Spaceship Titanic" competition. The goal is to predict which passengers were transported by a cosmic anomaly during the spaceship's voyage. This model serves as a practical application of data cleaning, feature engineering, and ensemble learning.

## 🛠️ Technical Stack
- **Language:** Python 3.10
- **Environment:** VS Code
- **Model:** Random Forest Classifier (Scikit-Learn)
- **Deployment:** Hugging Face Spaces (Gradio)
- **Data Handling:** Pandas, NumPy, Joblib

## 🚀 Key Features & Insights
- **Feature Engineering:** Extracted `Deck`, `Num`, and `Side` from the raw `Cabin` string to provide spatial context.
- **Spending Aggregation:** Created a `TotalSpending` feature by summing various amenities (Spa, VRDeck, etc.), which proved to be a high-importance feature.
- **Handling Missing Data:** Applied strategic mode and median imputation to maintain dataset integrity across 14+ features.
- **Model Performance:** Optimized for **Accuracy**, focusing on the strong correlation between `CryoSleep` status and survival rates.

## 📁 Repository Structure
- `app.py`: The Gradio web application script.
- `spaceship_titanic_model.pkl`: The trained Random Forest model.
- `feature_mappings.pkl`: Dictionary mappings for categorical encoding.
- `requirements.txt`: List of dependencies for reproduction.

## 📝 How to Use
1. Clone the repository.
2. Install dependencies: `pip install -r requirements.txt`.
3. Run the app: `python app.py`.
4. Enter passenger details in the UI to get a real-time prediction.

**Author:** Basak Tamer  
**Role:** Transitioning Data Scientist