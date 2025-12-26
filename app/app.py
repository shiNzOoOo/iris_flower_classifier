import streamlit as st
import joblib
import numpy as np

import os
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
model_path = os.path.join(BASE_DIR, "models", "iris_model.pkl")
model = joblib.load(model_path)


st.title("🌸 Iris Flower Classifier")

sepal_length = st.number_input("Sepal Length", 0.0)
sepal_width = st.number_input("Sepal Width", 0.0)
petal_length = st.number_input("Petal Length", 0.0)
petal_width = st.number_input("Petal Width", 0.0)

if st.button("Predict"):
    X = np.array([[sepal_length, sepal_width, petal_length, petal_width]])
    pred = model.predict(X)[0]
    st.success(f"Predicted Species: {pred}")
