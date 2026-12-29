# Wild Blueberry Yield Predictor

Streamlit app for the Kaggle Playground Series **Regression with a Wild Blueberry Yield Dataset** project.

- **Live App:** https://wild-blueberry-yield-predictor.streamlit.app
- **GitHub Repository:** https://github.com/mehmetbe-hash/wild-blueberry-yield-predictor

## Model Summary
- **Best Model:** `HistGradientBoostingRegressor` (saved as `model_hgb.joblib`)
- **Validation Metrics:** R2 = 0.8227, MAE = 340.10
- **Key Drivers:** `fruitset` and `seeds`

## Run Locally
```bash
pip install -r requirements.txt
streamlit run app.py
```
