''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
# Necessary Imports
import mysql.connector as mysql                   # Used for interacting with the MySQL database
import os                                         # Used for interacting with the system environment
from dotenv import load_dotenv                    # Used to read the credentials
import bcrypt
''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
# Configuration
load_dotenv()                 # Read in the environment variables for MySQL
db_config = {
    "host": os.environ['MYSQL_HOST'],
    "user": os.environ['MYSQL_USER'],
    "password": os.environ['MYSQL_PASSWORD'],
    "database": os.environ['MYSQL_DATABASE'],
    "port": os.environ['MYSQL_PORT']
}
session_config = {
    'session_key': os.environ['SESSION_KEY']
}
''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
# Define helper functions for CRUD operations
# CREATE SQL query
def create_machine(machine_name:str) -> int:
    db = mysql.connect(**db_config)
    cursor = db.cursor()
    query = "insert into machines (machine_name) values (%s)"
    values = (machine_name,)
    try:
        cursor.execute(query, values)
        db.commit()
    finally:
        db.close()
        return cursor.lastrowid

# SELECT SQL query
def select_machines(machine_id:int=None) -> list:
    db = mysql.connect(**db_config)
    cursor = db.cursor()
    if machine_id == None:
        query = f"select id, machine_name from machines;"
        cursor.execute(query)
        result = cursor.fetchall()
    else:
        query = f"select id, machine_name from machines where id={machine_id};"
        cursor.execute(query)
        result = cursor.fetchone()
    db.close()
    return result

# UPDATE SQL query
def update_machine(machine_id:int, machine_name:str) -> bool:
    db = mysql.connect(**db_config)
    cursor = db.cursor()
    query = "update machines set machine_name=%s where id=%s;"
    values = (machine_name, machine_id)
    cursor.execute(query, values)
    db.commit()
    db.close()
    return True if cursor.rowcount == 1 else False

# DELETE SQL query
def delete_machine(machine_id:int) -> bool:
    db = mysql.connect(**db_config)
    cursor = db.cursor()
    cursor.execute(f"delete from machines where id={machine_id};")
    db.commit()
    db.close()
    return True if cursor.rowcount == 1 else False

def get_machine_id(machine_name: str) -> int:
    db = mysql.connect(**db_config)
    cursor = db.cursor()
    query = 'select id from machines where machine_name=%s'
    cursor.execute(query, (machine_name,))
    result = cursor.fetchone()
    cursor.close()
    db.close()
    if result is not None:
        return result[0]
    else:
        return 0