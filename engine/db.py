import csv
import sqlite3

con = sqlite3.connect("jarvis.db")
cursor = con.cursor()


# query = "CREATE TABLE IF NOT EXISTS sys_command(id integer primary key, name VARCHAR(100), path VARCHAR(1000))"
# cursor.execute(query)

# query = "INSERT INTO sys_command VALUES (null,'msedge','C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\Microsoft Edge.exe')"
# cursor.execute(query)
# con.commit()


# query = "INSERT INTO sys_command VALUES (null,'onenote','C:\\Program Files\\Microsoft Office\\root\\Office16\\ONENOTE.exe')"
# cursor.execute(query)
# con.commit()

# query = "CREATE TABLE IF NOT EXISTS web_command(id integer primary key, name VARCHAR(100), url VARCHAR(1000))"
# cursor.execute(query)

# query = "INSERT INTO web_command VALUES (null,'canva','https://www.canva.com/')"
# cursor.execute(query)
# con.commit()

# query = "INSERT INTO web_command VALUES (null,'youtube','https://www.youtube.com/')"
# cursor.execute(query)
# con.commit()


# app_name="msedge"
# cursor.execute(
#     "SELECT path FROM sys_command WHERE name IN(?)",(app_name,))
# results = cursor.fetchall()
# print(results)

# Create a table with the desired columns
# cursor.execute('''CREATE TABLE IF NOT EXISTS contacts (id integer primary key, name VARCHAR(200),lastname VARCHAR(200), mobile_no VARCHAR(255), email VARCHAR(255) NULL)''')
# cursor.execute("DROP TABLE IF EXISTS contacts")
# con.commit()
#### 3. Import CSV file into database


# Specify the column indices you want to import (0-based index)
# Example: Importing the 1st and 3rd columns
# cursor.execute("DELETE FROM contacts")
# con.commit()
# desired_columns_indices = [0,1,2,18]

# # # # # Read data from CSV and insert into SQLite table for the desired columns
# with open('contacts.csv', 'r', encoding='utf-8') as csvfile:
#     csvreader = csv.reader(csvfile)
#     for row in csvreader:
#         # selected_data = [row[i] for i in desired_columns_indices]
#         first_name = row[0].strip()
#         last_name = row[1].strip()
#         last_name = row[2].strip()
#         mobile_no = row[18].strip()

#         # first + last name combine
#         full_name = f"{first_name} {last_name}".strip()
#         cursor.execute(''' INSERT INTO contacts (id, 'name', 'mobile_no') VALUES (null, ?, ?);''', (full_name, mobile_no))

# # Commit changes and close connection
# con.commit()
# con.close()

#### 4. Insert Single contacts (Optional)

# --------------ye optional part hai----------
# query = "INSERT INTO contacts VALUES (null,'shivani','', '7302960332','null')"
# cursor.execute(query)
# con.commit()

#### 5. Search Contacts from database


# query = 'ujjwal bro'
# query = query.strip().lower()

# cursor.execute("SELECT mobile_no FROM contacts WHERE LOWER(name) LIKE ? OR LOWER(name) LIKE ?", ('%' + query + '%', query + '%'))
# results = cursor.fetchall()
# #print(results[0][0])
# if results:
#     for row in results:
#         print(row[0])
# else:
#     print("No matching contacts found")




