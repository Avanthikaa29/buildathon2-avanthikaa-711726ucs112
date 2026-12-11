import streamlit as st
st.title("BMI CALCULATOR")
st.write("Find Out Your Body Weight In Seconds")
name=st.text_input("Your Name")
col1,col2=st.columns(2)
height_cm=col1.number_input("Height (cm)",min_value=100,max_value=250,value=147)
weight_kg=col2.number_input("Weight (kg)",min_value=20,max_value=250,value=60)
if st.button("Calculate my BMI"):
    bmi=weight_kg/(height_cm/100)**2
    st.write(f"{name}, your BMI is {bmi:.2f}")
    st.balloons()


