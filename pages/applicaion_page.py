import streamlit as st 
from services.application_services import add_application
from services.job_services import fetch_job
from services.company_services import get_companies 

def show_page():
    st.title("Add Application")

    companies=get_companies()

    company_dict={name:cid for cid,name in companies}
    selected_company=st.selectbox("select company",list(company_dict.keys()))

    # fetch jobs for selected company 
    if selected_company:
        company_id=company_dict[selected_company] # it gets the id of the user selected
        #company
        jobs=fetch_job(company_id) # it returns the job id and role 

        job_dict={role:jid for jid,role in jobs}
        selected_job=st.selectbox("Select Role",list(job_dict.keys()))

        applied_date=st.date_input("Applied Date")
        status = st.selectbox("Status", ['Applied','Under Review','Interview Scheduled','Interviewing','Rejected','Selected','On Hold'])
        source = st.selectbox("Source", ['LinkedIn','Naukri','Company Website','Referral','Campus Placement','Indeed'])

        if st.button("Submit"):
            job_id=job_dict[selected_job]
            add_application(job_id,applied_date,status,source)
            st.success("application added")



