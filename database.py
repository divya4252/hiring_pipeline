import mysql.connector

def get_connection():
    connection = mysql.connector.connect(
        host = 'localhost',
        user = 'root',
        password = '###Divya4252',
        database ='hiring_project'
    )

    return connection