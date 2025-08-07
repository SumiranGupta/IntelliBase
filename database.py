import sqlite3  # Imports the SQLite module to interact with .db files.

# Database setup
connection=sqlite3.connect("student.db")

# Create cursor. Cursor is used to execute SQL commands on the database.
cursor=connection.cursor()

# Create the table
create_table_query="""
CREATE TABLE IF NOT EXISTS STUDENT (
    NAME    VARCHAR(25),
    COURSE   VARCHAR(25),
    SECTION VARCHAR(25),
    MARKS   INT
);
"""

cursor.execute(create_table_query)

# Insert Records
sql_query = """INSERT INTO STUDENT (NAME, COURSE, SECTION, MARKS) VALUES (?, ?, ?, ?)"""
values = [
    ('Student1', 'Data Science', 'A', 90),
    ('Student2', 'Data Science', 'B', 100),
    ('Student3', 'Data Science', 'A', 86),
    ('Student4', 'DEVOPS', 'A', 50),
    ('Student5', 'DEVOPS', 'A', 35)
]

# Inserts all values into the STUDENT table in one go.
cursor.executemany(sql_query, values)
connection.commit()  # Saves the changes permanently to student.db.

# Display the records. Fetches and prints all rows from the STUDENT table (for verification).
data=cursor.execute("""Select * from STUDENT""")
for row in data:
    print(row)

if connection:
    connection.close()