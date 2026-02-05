# from database import connection 
# def company_service(company_name,location,industry):
#     db=connection()
#     cur=db.cursor()
#     query='insert into companies(company_name,location,industry) values (%s,%s,%s)'
#     values =company_name,location,industry
#     cur.execute(query,values)
#     db.commit()
#     cur.close()
#     db.close()