import streamlit as st

st.title('This is my first application')

name = st.text_input("enter your name")

mobile_no = st.text_input('enter your mobile number')

address = st.text_input("enter your address")


if st.button('submit'):
    st.success('Registred')
    