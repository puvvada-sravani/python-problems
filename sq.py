import sqlite3
#Create or connect to a database file
conn=sqlite3.connect("school.db")
#Create a cursor object to execute SQL commands
cursor=conn.cursor()
#Drop table if exists
cursor.execute("DROP TABLE IF EXISTS mca")
#Create a table
cursor.execute('''
               CREATE TABLE IF NOT EXISTS mca(
                  id INTEGER PRIMARY KEY AUTOINCREMENT,
                  name TEXT,
                  age INTEGER,
                  color TEXT)''')
#COMMIT() save the changes
#Always use IF NOT EXISTS to avoid errors
conn.commit()
#INSERTING DATA
cursor.execute('''
               INSERT INTO mca(name,age,color)
               VALUES(?,?,?)''',("Remo",20,"black"))
conn.commit()
#Fetch the data 
cursor.execute("SELECT * FROM mca")
rows=cursor.fetchall()
for row in rows:
   print(row)
#Close the connection
conn.close()
