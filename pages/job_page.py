import streamlit as st
from services.company_services import get_companies
from services.job_services import add_job
def show_page():
    st.title("Add Job")

    # Fetch companies
    companies = get_companies()

    if not companies:
        st.warning("No companies found. Please add company first.")
    else:
        # Convert to dictionary {company_name: company_id}
        company_dict = {name: cid for cid, name in companies}
        selected_company = st.selectbox("Select Company", list(company_dict.keys()))

        job_type = st.text_input("Job Type (Intern / Full-Time)")
        role = st.text_input("Role (Python Developer etc.)")

        if st.button("Save Job"):
            company_id = company_dict[selected_company]
            add_job(company_id, job_type, role)
            st.success("Job added successfully!")
