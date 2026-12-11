# 🏎️ F1 Race Result Predictor

An end-to-end Machine Learning project that analyzes historical Formula 1 race data and predicts driver finishing positions using a Gradient Boosting model.

## 🚀 Project Overview

PITWALL AI is a Formula 1 prediction application built using Python, Scikit-learn and Streamlit.

The project uses historical race performance, starting grid positions, driver statistics, constructor statistics and circuit history to estimate race finishing positions.

## ✨ Features

- Historical F1 race data analysis.
- Data cleaning and feature engineering.
- Driver and constructor performance analysis.
- Historical race prediction dashboard.
- Future race prediction interface.
- Automatic constructor selection when a driver is selected.
- Starting grid position input.
- Predicted finishing position display.
- Interactive Streamlit dashboard.

## 🧠 Machine Learning Models

Three regression models were trained and evaluated:

| Model | MAE | RMSE | R² |
|---|---:|---:|---:|
| Random Forest | 3.4315 | 4.3045 | 0.4417 |
| Gradient Boosting | 3.2061 | 4.2574 | 0.4539 |
| XGBoost | 3.2634 | 4.1496 | 0.4812 |

**Selected Model:** Gradient Boosting Regressor (lowest MAE).

Evaluation used historical data from 2023–2024, with training data from 2000–2022.

## 📊 Dataset

- Source: [Formula 1 World Championship Dataset – Kaggle](https://www.kaggle.com/datasets/rohanrao/formula-1-world-championship-1950-2020)
- Historical data used: 1994–2024.
- Total records: 12,358.

## 🛠️ Tech Stack

- **Programming:** Python
- **Data Analysis:** Pandas, NumPy
- **Visualization:** Matplotlib, Seaborn
- **Machine Learning:** Scikit-learn, XGBoost
- **Model Storage:** Joblib
- **Web Application:** Streamlit
- **Development:** VS Code, Jupyter Notebook
- **Version Control:** Git and GitHub

## 📁 Project Structure

```text
F1-Race-Result-Predictor/
│
├── app/
│   ├── app.py
│   └── pages/
│       └── 1_Future_Race_Predictor.py
│
├── data/
│
├── models/
│   ├── features.joblib
│   ├── gradient_boosting_model.joblib
│   └── preprocessor.joblib
│
├── notebooks/
│   ├── 03_feature_engineering_clean.ipynb
│   ├── 04_data_preprocessing_clean.ipynb
│   ├── 05_model_training.ipynb
│   └── outputs/
│
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Bhargav22btrcl043/F1-Race-Result-Predictor.git
```

### 2. Open the project folder

```bash
cd F1-Race-Result-Predictor
```

### 3. Create a virtual environment

```bash
python3 -m venv venv
```

### 4. Activate the environment

```bash
source venv/bin/activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
streamlit run app/app.py
```

## 📈 Model Evaluation

The models were evaluated using:

- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)
- R-squared (R²)

The Gradient Boosting model achieved the lowest MAE among the three evaluated models.

## ⚠️ Important Notes

- Model predictions are estimates, not guaranteed race outcomes.
- Historical evaluation uses the 2023–2024 seasons as the test set.
- The future prediction feature is experimental.
- Future predictions depend on manually supplied driver and starting-grid information.
- The current historical dataset ends in 2024; the model requires updated data and further validation for newer seasons.
- The current future predictor estimates an individual driver's finishing position. It is not yet a fully validated 20-driver race-order prediction system.

---

⭐ If you find this project interesting, consider giving the repository a star!

