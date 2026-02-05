import mysql.connector 
# import os 
# password=os.getenv('DB_PASSWORD')
def connection():
    return mysql.connector.connect(host='localhost',user='root',password='1234',database='tracker')