import mysql.connector

# Connect to MySQL (update with your credentials)
mydb = mysql.connector.connect(
    host="localhost",       # Your MySQL server (e.g., "localhost")
    user="yourusername",    # Your MySQL username
    password="yourpassword" # Your MySQL password
)

# Create a cursor to execute queries
mycursor = mydb.cursor()

# Example: Show existing databases
mycursor.execute("SHOW DATABASES")
print("Databases:")
for db in mycursor:
    print(db)

# Close the connection
mydb.close()
