from database.db import connection 

def fetch_job(company_id):
    db=connection()
    cur=db.cursor()
    query=("select job_id,role from job where company_id=%s")
    cur.execute(query,(company_id,))
    data=cur.fetchall()
    cur.close()
    db.close()
    return data

def add_job(company_id,job_type,role):
    db = connection()
    cur = db.cursor()
    query = "INSERT INTO job(company_id,job_type,role) VALUES (%s, %s, %s)"
    values = company_id,job_type,role
    cur.execute(query,values)
    db.commit()
    cur.close()
    db.close()

