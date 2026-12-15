
import streamlit as st
import pandas as pd
import joblib

st.set_page_config(page_title="Surface Roughness Prediction")

st.title("Surface Roughness Prediction")
st.write("Machine Learning-Based Turning Operations")

@st.cache_resource
def load_model():
    return joblib.load("surface_roughness_model.pkl")

model = load_model()

st.subheader("Enter Machining Parameters")

vc = st.number_input("Cutting Speed (Vc)", value=150.0)
feed = st.number_input("Feed Rate (f)", value=0.1)
depth = st.number_input("Depth of Cut (d)", value=1.0)

phi = st.selectbox("ϕ", ["D30", "D50"])
vb = st.selectbox("Tool Wear (VB)", ["New", "Worn"])
position = st.selectbox("Position (P)", ["Chuck", "Middle", "Live centre"])
theta = st.number_input("Angular Position (theta)", value=0.0)

if st.button("Predict Ra"):
    input_data = pd.DataFrame([{
        "Vc": vc,
        "f": feed,
        "d": depth,
        "ϕ": phi,
        "VB": vb,
        "P": position,
        "theta": theta
    }])

    try:
        prediction = model.predict(input_data)[0]
        st.success(f"Predicted Surface Roughness (Ra): {prediction:.4f}")
    except Exception as e:
        st.error(f"Prediction error: {e}")
