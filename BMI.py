import streamlit as st
st.title("BMI calculator")
weight=st.text_input("enter your weight")
height=st.text_input("enter your height")

if st.button("calculate"):
	BMI=float(weight) / (float(height)**2)
	st.success(f"your BMI is {BMI:.2f}")