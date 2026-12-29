---
title: Wild Blueberry Yield Predictor
emoji: 🫐
colorFrom: blue
colorTo: indigo
sdk: streamlit
app_file: app.py
pinned: false
---

# Wild Blueberry Yield Predictor

Streamlit app for the Kaggle Playground Series **Regression with a Wild Blueberry Yield Dataset** project.

## Model Summary
- **Best Model:** `HistGradientBoostingRegressor` (saved as `model_hgb.joblib`)
- **Validation Metrics:** R2 = 0.8227, MAE = 340.10
- **Key Drivers:** `fruitset` and `seeds`

## Run Locally
```bash
pip install -r requirements.txt
streamlit run app.py