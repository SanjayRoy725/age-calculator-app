import streamlit as st
from datetime import date

st.title("🧮⏳ Age_calculator_app")
today = date.today()
st.write(f"🗓️ Today date is {today}")


dob = st.date_input("Enter your date of birth" , min_value = date(1990,1,1) , max_value = today)

if dob > today:
    st.error("date of birth cannot be in future")
else:
    age_years = today.year - dob.year
    if (today.month , today.day) < (dob.month , dob.day):
        age_years -= 1
    st.success(f"👨 / 👩 / 🧑 Your current age is {age_years} years")