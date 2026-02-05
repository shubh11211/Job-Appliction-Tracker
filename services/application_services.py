from database.db import connection
# def connection():
#     return mysql.connector.connect(host='localhost',user='root',password='1234',database='tracker')
def add_application(job_id,applied_date,status,source):
    db=connection()
    cur=db.cursor()
    query='insert into application(job_id,applied_date,status,source) values (%s,%s,%s,%s)'
    values =job_id,applied_date,status,source
    cur.execute(query,values)
    db.commit()
    cur.close()
    db.close()