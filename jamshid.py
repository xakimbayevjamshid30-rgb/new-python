# 1 import psycopg2

# from db import db_connect

# ulanish = db_connect()
# cursor = ulanish.cursor()
# ulanish.autocommit = True

# cursor.execute("""
#        CREATE TABLE subjects(
#            id SERIAL PRIMARY KEY,
#            name VARCHAR(100)
#                )
# """)
# print("Ishladi")
# cursor.execute("""
#     CREATE TABLE talabalar (
#         id SERIAL PRIMARY KEY,
#         name VARCHAR(100)
#     )
# """)


# cursor.execute("""
#     CREATE TABLE enrollments (
#         id SERIAL PRIMARY KEY,
#         subject VARCHAR(100)
#     )
# """)

# print("Ishladi")
# cursor.execute(
#     "SELECT *FROM talabalr(name) VALUES (nizomidin)"
# )

# 2

# import psycopg2
# from db import db_connect

# ulanish = db_connect()
# cursor = ulanish.cursor()
# ulanish.autocommit = True


# cursor.execute("""
#     CREATE TABLE IF NOT EXISTS authors(
#         id SERIAL PRIMARY KEY,
#         name VARCHAR(100)
#     )
# """)


# cursor.execute(""" 
#     CREATE TABLE IF NOT Y KEY,
#         name VARCHAR(100),
#         author_id INTEGER REFERENCES authors(id)
#     )
# """)

# cursor.execute("INSERT INTO authors(name) VALUES('nizom') RETURNING id")
# author_id = cursor.fetchone()[0]

# cursor.execute(f"INSERT INTO books(name, author_id) VALUES('Python kitob', {author_id})")
# cursor.execute("""
#     SELECT authors.name, books.name
#     FROM authors
#     LEFT JOIN books ON authors.id = books.author_id
# """)

# rows = cursor.fetchall()
# for row in rows:
#     print(row)






# 3

# import psycopg2
# from db import db_connect

# ulanish = db_connect()
# cursor = ulanish.cursor()
# ulanish.autocommit = True

# DATABASE yaratish
# cursor.execute("CREATE DATABASE market")
# print('😀  yaratildi')


# cursor.execute(""" 
#     CREATE TABLE  market(
#         id SERIAL PRIMARY KEY,
#         brand VARCHAR(100),
#         model VARCHAR(100),
#         price NUMERIC(10,2)
#     )
# """)
# print('😀 yaratildi')


# cursor.execute(
#     "INSERT INTO market (brand, model, price) VALUES "
#     "('Artel', 'TV 90', 15000000), "ss
#     "('Artel', 'muzlatgich', 100000000), "
#     "('Samsung', 'S25 Ultra', 150000000), "
#     "('Samsung', 'TV 90', 200000000)"
# )
# print('😀 yaratildi')
# cursor.execute(
# # "SELECT * FROM market WHERE brand  IN ('Artel')"
# )
# rows = cursor.fetchall()
# for row in rows:
#     print(row)
# cursor.close()
# ulanish.close()


# 4


# import psycopg2
# from db import db_connect

# ulanish = db_connect()
# cursor = ulanish.cursor()
# ulanish.autocommit = True

# # cursor.execute("CREATE DATABASE raestaron")
# # print('😀  yaratildi')


# cursor.execute(
#     """CREAT TABLE mijoz(
#     id SERIAL PRIMARY KEY
#     name VARCHAR(100)
#     buyurma VARCHAR(100)
#     )"""
# )
# print("ISHLDI 😀")




  


# 50710118300011



# 5


# import psycopg2
# from db import db_connect

# ulanish = db_connect()
# cursor = ulanish.cursor()
# ulanish.autocommit = True
      
# cursor.execute("CREATE DATABASE scholl")
# print('  yaratildi')

# cursor.execute(""" 
#     CREATE TABLE  student(
#         id SERIAL PRIMARY KEY,
#         name VARCHAR(100)
#     )
# """)
# print('😀 yaratildi')

# cursor.execute(""" 
#     CREATE TABLE  teachers(
#         id SERIAL PRIMARY KEY,
#         name VARCHAR(100)
#     )
# """)
# print(' yaratildi')

# cursor.execute(" INSERT INTO teachers(name,subject) VALUES('Mirzobek','backent')")

# cursor.execute(
#     "SELECT * FROM student CROSS JOIN teachers"
# )
# rows =cursor.fetchall()
# for row in rows:
#     print("row")






import psycopg2
from db import db_connect

ulanish = db_connect()
ulanish.autocommit = True

cursor = ulanish.cursor()

# cursor.execute("CREATE DATABASE restaran")
# print("ishladi")

# cursor.execute("""
#     CREATE TABLE orders(
#         id SERIAL PRIMARY KEY,
#         product VARCHAR(100)
#     )
# """)

# print("yaratildi")

# cursor.execute("INSERT INTO orders(product) VALUES('lavash')")
# print("ishladi")

cursor.execute("""
    SELECT COUNT(id), product
    FROM orders
    GROUP BY product
""")

rows = cursor.fetchall()

for row in rows:
    print(row)





















































