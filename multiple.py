import sqlite3
#create a database and conect the database
conn=sqlite3.connect("tollywood.db")
#cursor object
cursor=conn.cursor()
#Drop  table and duplicate values 
cursor.execute("DROP TABLE IF EXISTS heroes")
#create a table
cursor.execute('''
               CREATE TABLE IF NOT EXISTS heroes(
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               hero_name TEXT,
               age INCREMENT)
               ''')
#commit()
conn.commit()
#insert data 
heroes=[
   ("Prabhas",43),
   ("Mahesh babu",51),
   ("Allu arjun",44),
   ("Ram charan",41),
   ("Pawan kalyan",55),
   ("Dhanush",46)
]
cursor.executemany('''
                   INSERT INTO heroes(hero_name,age)
                   VALUES(?,?)''',heroes)
conn.commit()
#Fetch the data
cursor.execute('SELECT *FROM heroes')
for row in cursor.fetchall():
   print(row)
#close
conn.close()

