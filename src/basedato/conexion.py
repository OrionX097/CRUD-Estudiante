from peewee import MySQLDatabase

#local
db = MySQLDatabase(
    "estudiante-db",
    user="root",
    password="",
    host="localhost",
    port=3306
)