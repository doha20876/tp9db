import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Doha0420@888",
    database="universite"
)

if conn.is_connected():
    print("Connexion réussie")

conn.close()
