from database.connection import database_conn
conn=database_conn()
cur=conn.cursor()

cur.execute("""
create table if not exists users(
id serial primary key,
name varchar(50) not null,
email varchar(50) unique not null,
password varchar(50) not null,
role varchar(10) not null)
""")

cur.execute(
    """
create table if not exists chats(
id serial primary key,
user_id integer references users(id),
usermessages text not null,
aireply text not null)
""")


conn.commit()
cur.close()
conn.close()
print("Tables Created Successfully")