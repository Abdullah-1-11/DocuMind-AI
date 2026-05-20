import psycopg2
def database_conn():
    conn=psycopg2.connect(
    host="localhost",
    database="Ragchatbot",
    user="postgres",
    password="1234",
    port="5432"
    )
    
    return conn