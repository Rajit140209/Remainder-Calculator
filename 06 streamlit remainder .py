import streamlit as st

st.title("Remainder Calculator")

# Get user input
a = st.number_input("Enter the numerator:", step=1, format="%d")
b = st.number_input("Enter the denominator:", step=1, format="%d")

# Check if b is zero
if b != 0:
    remainder = a % b
    st.write("The remainder is:", remainder)
else:
    st.error("Error: Division by zero is not allowed.")