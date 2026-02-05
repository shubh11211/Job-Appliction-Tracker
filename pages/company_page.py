import streamlit as st 
from services.add_company import add_company
st.set_page_config(layout='wide')
def show_page():
    st.header("Add Company")


    company_name=st.text_input("Company")
    location=st.text_input("Enter the location")
    industry=st.text_input("Industry")

    if st.button("Save Details"):
        add_company(company_name,location,industry)
        st.success("infromation saved successfully")




