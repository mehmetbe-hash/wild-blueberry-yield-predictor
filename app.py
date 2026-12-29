import joblib
import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Wild Blueberry Yield Predictor", layout="centered")

st.title("Wild Blueberry Yield Predictor")
st.write("Predict wild blueberry yield using the trained HistGradientBoostingRegressor model.")

model = joblib.load("model_hgb.joblib")

# Eğitimde kullanılan 16 özellik (notebook'taki sırayla eşleştirin)
feature_names = [
    "clonesize",
    "honeybee",
    "bumbles",
    "andrena",
    "osmia",
    "MaxOfUpperTRange",
    "MinOfUpperTRange",
    "AverageOfUpperTRange",
    "MaxOfLowerTRange",
    "MinOfLowerTRange",
    "AverageOfLowerTRange",
    "RainingDays",
    "AverageRainingDays",
    "fruitset",
    "fruitmass",
    "seeds",
]

defaults = {
    "clonesize": 12.5,
    "honeybee": 0.5,
    "bumbles": 0.25,
    "andrena": 0.4,
    "osmia": 0.4,
    "MaxOfUpperTRange": 71.7,
    "MinOfUpperTRange": 43.6,
    "AverageOfUpperTRange": 56.4,
    "MaxOfLowerTRange": 48.2,
    "MinOfLowerTRange": 29.0,
    "AverageOfLowerTRange": 39.3,
    "RainingDays": 18.0,
    "AverageRainingDays": 0.32,
    "fruitset": 0.50,
    "fruitmass": 0.45,
    "seeds": 36.0,
}

inputs = {}
col1, col2 = st.columns(2)

for idx, name in enumerate(feature_names):
    target_col = col1 if idx % 2 == 0 else col2
    step = 0.01 if name in ("honeybee", "bumbles", "andrena", "osmia", "AverageRainingDays", "fruitset", "fruitmass") else 0.5
    inputs[name] = target_col.number_input(name, value=float(defaults[name]), step=step)

if st.button("Predict Yield"):
    row = pd.DataFrame([[inputs[name] for name in feature_names]], columns=feature_names)
    pred = float(model.predict(row)[0])
    st.success(f"Estimated Yield: {pred:.2f}")