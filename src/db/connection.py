import pyodbc
from src.config import DB_CONFIG
import logging

logging.basicConfig(filename="logs/app.log", level=logging.INFO, format="%(asctime)s -%(levelname)s - %(message)s")

class DataBaseConnection:
    def __init__(self):
        self.connection = None
    def connect(self):
        try:
            connection_string = (
                    "DRIVER={ODBC Driver 17 for SQL Server};"
                    "SERVER=DESKTOP-66TTP1B;"
                    "DATABASE=VentasBD;"
                    "Trusted_Connection=yes;"
            )
            self.connection = pyodbc.connect(connection_string)
            logging.info("Conexión establecida correctamente con SQL.")
            print("✅ Conexión exitosa a la Base de Datos.")
        except Exception as e:
            logging.error(f"Error al conectar con SQL: {e}")
            print(f"❌ Error al intentar conectarse a la Base de Datos: {e}")

            
    def execute_query(self, query):
        if not self.connection:
            print("No hay conexión activa, conecte a SQL primero.")
            return None
        try:
            cursor = self.connection.cursor()
            cursor.execute(query)
            rows = cursor.fetchall()
            return rows
        except Exception as e:
            logging.error(f"Error al ejecutar la consulta {e}")
            print(f"Error al ejecutar la consulta {e}")
            return None
        

    def close(self):
        if self.connection:
            self.connection.close()
            logging.info("Conexión con SQL cerrada")
            print("Conexion Cerrada")

        
