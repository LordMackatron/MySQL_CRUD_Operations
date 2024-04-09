import mysql.connector
from mysql.connector import Error


# importing of modules holding queries
import create_database_query




# create a function to establish/maintain connection from main.py to mysql
def create_server_connection(host_name, user_name, user_password):
    # In the code above, "db_name" was added as the fourth argument
    connection = None
    try:
        connection = mysql.connector.connect(
            host = host_name,
            user = user_name,
            passwd = user_password,
        )
        print("MySQL Database connection successful!!")
    except Error as err:
        print(f"Error {err}")

    return connection

# create a function to create the database from main.py in MySQL
def create_database(connection, query):
    cursor = connection.cursor()
    try:
        cursor.execute(query)
        print("Database Created Successfully!!")
    except Error as err:
        print(f"Error {err}")
    # create a query to create database



# Call function
connection = create_server_connection("localhost", "root", "student")

#call create database function
create_database(connection, create_database_query.create_database_query)