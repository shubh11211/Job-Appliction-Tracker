from database.db import connection

def get_companies():
    db=connection()
    cur=db.cursor()
    cur.execute("select company_id,company_name from companies")
    data=cur.fetchall()
    cur.close()
    db.close()
    return data 
