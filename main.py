import mysql.connector
from mysql.connector import Error


# importing of modules holding queries
import create_database_query
import queries_for_tables_creation
import queries_for_populating_data_table
import queries_for_reading_data_tables



# create a function to establish/maintain connection from main.py to mysql
def create_server_connection(host_name, user_name, user_password, db_name):
    # In the code above, "db_name" was added as the fourth argument
    connection = None
    try:
        connection = mysql.connector.connect(
            host = host_name,
            user = user_name,
            passwd = user_password,
            database = db_name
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


# create a function to run queries for database
def execute_query(connection, query):
    cursor = connection.cursor()
    try:
        cursor.execute(query)
        connection.commit()
        print("Query successful!")
    except Error as err:
        print(f"Error {err}")


# create a function to read the information from your data table
def read_query(connection, query):
    cursor = connection.cursor()
    result = None
    try:
        cursor.execute(query)
        result = cursor.fetchall()
        return result
    except Error as err:
        print(f"Error {err}")


# Call function
connection = create_server_connection("localhost", "root", "student", "school")

# call function to execute queries to populate db with tables
clients = read_query(connection, queries_for_reading_data_tables.display_client_table)
for client_data in clients:
    print(client_data)
print()

courses = read_query(connection, queries_for_reading_data_tables.display_course_table)
for course_data in courses:
    print(course_data)
print()

participants = read_query(connection, queries_for_reading_data_tables.display_participant_table)
for participant_data in participants:
    print(participant_data)
print()

teachers = read_query(connection, queries_for_reading_data_tables.display_teacher_table)
for teacher_data in teachers:
    print(teacher_data)
print()
