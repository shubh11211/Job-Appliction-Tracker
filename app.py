import streamlit as st 

st.set_page_config(page_title="Main Page",layout='wide')

options=st.radio("Go To:",['Add Company',
                           'Add Job',
                           'Add Application'])
if options=='Add Company':
    from pages.company_page import show_page
    show_page()
elif options=='Add Application':
    from pages.applicaion_page import show_page
    show_page()
elif options=='Add Job':
    from pages.job_page import show_page 
    show_page()