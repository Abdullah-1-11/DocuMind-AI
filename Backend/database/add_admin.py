from database.connection import execute_query

query="insert into users(name,email,password,role) values(%s,%s,%s,%s)"
values=("admin","admin@gmail.com","admin123","admin")

execute_query(query,values)

print("Admin Added Successfully")