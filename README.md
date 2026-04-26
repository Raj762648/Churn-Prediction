# Customer Churn Classification (Telco Dataset)

## 📌 Project Overview
This project focuses on predicting **customer churn** using the Telco Customer Churn dataset. The goal is to identify customers who are likely to leave a telecom service provider and enable proactive retention strategies.

The project includes:
- Data preprocessing and feature engineering
- Training multiple machine learning models
- Hyperparameter tuning
- Experiment tracking using MLflow
- Model evaluation and comparison

---

## 📂 Dataset
The dataset used is the **Telco Customer Churn dataset**, which contains customer demographics, account information, and service usage details.

Typical features include:
- Customer demographics (gender, senior citizen, partner, dependents)
- Account information (tenure, contract type, payment method)
- Services subscribed (internet service, phone service, etc.)
- Billing information (monthly charges, total charges)
- Target variable: `Churn` (Yes/No)

---

## ⚙️ Project Workflow

### 1. Data Preprocessing
- Handling missing values
- Encoding categorical variables
- Feature scaling for numerical features
- Train-test split

### 2. Exploratory Data Analysis (EDA)
- Churn distribution analysis
- Correlation analysis
- Feature importance insights

### 3. Model Training
Multiple machine learning models were trained, including:

- Logistic Regression
- Random Forest Classifier
- XGBoost Classifier

---

### 4. Hyperparameter Tuning
Hyperparameter optimization was performed using:
- GridSearchCV

Key tuned parameters include:
- Tree depth
- Number of estimators
- Learning rate

---

### 5. Experiment Tracking (MLflow)
All experiments were tracked using **MLflow**, including:
- Model parameters
- Evaluation metrics
- Model artifacts
- Best model selection

---

## 📊 Evaluation Metrics
Model performance was evaluated using:
- Accuracy
- F1-score
- ROC-AUC

### 🏆 Best Model Performance

| Metric       | Score |
|--------------|-------|
| Accuracy     | [0.8012] |
| F1 Score     | [0.5614] |
| ROC-AUC      | [0.8438] |

---

## 🥇 Best Model
- Model Name: **[XGBoost]**
- Reason for selection: Based on highest validation score / ROC-AUC / balanced performance

---