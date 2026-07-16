import psycopg2
from psycopg2.extras import RealDictCursor

from config.database_config import (
    DB_HOST,
    DB_NAME,
    DB_USER,
    DB_PASSWORD,
    DB_PORT
)


class Database:

    def __init__(self):

        self.host = DB_HOST
        self.database = DB_NAME
        self.user = DB_USER
        self.password = DB_PASSWORD
        self.port = DB_PORT

        self.connection = None

    def connect(self):

        try:

            self.connection = psycopg2.connect(

                host=self.host,
                database=self.database,
                user=self.user,
                password=self.password,
                port=self.port,
                cursor_factory=RealDictCursor

            )

            print("✅ Conectado a PostgreSQL")

            return self.connection

        except Exception as e:

            print("❌ Error de conexión")
            print(e)

            return None

    def close(self):

        if self.connection:

            self.connection.close()