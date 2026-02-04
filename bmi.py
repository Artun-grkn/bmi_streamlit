import streamlit as st

st.title("BMI calculator")

lengte = st.slider("Lengte (meter)", 0.5, 2.5)
gewicht = st.slider("Gewicht (kg)", 1, 120)

bmi = gewicht / (lengte ** 2)
st.write(f"BMI: **{bmi:.1f}**")

