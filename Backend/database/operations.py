from database.connection import database_conn
def execute_query(query,values=None,fetchone=False,fethchall=False):
    conn=database_conn()
    cur=conn.cursor()
    cur.execute(query,values)
    data=None
    if fetchone:
        data=cur.fetchone()
    if fethchall:
        data=cur.fetchall()

    conn.commit()
    cur.close()
    conn.close()
    return data