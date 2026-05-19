import streamlit as st
st.title("Welcome to the BMI calculator App")

weight = st.number_input("Enter your weight in kg")
status = st.radio("Select your status:", ("cms", "meters","feet"))

try:
    if status == "cms":
        height = st.number_input("Enter your height in cm")
        bmi = weight / ((height / 100) ** 2)
    elif status == "meters":
        height = st.number_input("Enter your height in m")
        bmi = weight / ((height) ** 2)
    elif status == "feet":
        height = st.number_input("Enter your height in feet")
        bmi = weight / ((height / 3.28) ** 2)
except:
    print("Please enter your weight in kg")

if(st.button("Calculate")):
    st.write("Your Bmi index is {}".format(bmi))

    if bmi < 16:
        st.error("You are extremly underweight")
    elif (bmi >= 16) and (bmi < 18.5):
        st.warning("Your are underweight")
    elif (bmi >=18.5) and (bmi < 25):
        st.warning("Your are Healthy")
    elif (bmi >=25) and (bmi < 30):
        st.warning("Your are  overweight")
    elif bmi > 30:
        st.warning("Your are extremly overweight")
    st.balloons()
