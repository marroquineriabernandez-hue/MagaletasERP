from database.connection import Database

db = Database()

conexion = db.connect()

if conexion:

    print("Todo funciona correctamente.")

    db.close()