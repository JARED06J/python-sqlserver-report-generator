"""
Punto de entrada principal de AutoReportManager.
Permite ejecutar tareas desde consola, como:
  - generar un reporte manualmente
  - programar su ejecución automática
"""

import sys
from scheduler.auto_report import start_scheduler
from db.connection import DataBaseConnection
import logging
from datetime import datetime

logging.basicConfig(
    filename="logs/app.log",
    level=logging.INFO,
    format="%(asctime)s -%(levelname)s -%(message)s"
)

def test_connection():
    """
    Prueba la conexión a SQL Server y muestra las primeras filas de una tabla.
    """
    print("Probando la conexión con la Base de Datos...\n")
    db = DataBaseConnection()
    db.connect()

    query = "SELECT TOP 5 * FROM Ventas"
    results = db.execute_query(query)

    if results:
        print("Conexión exitosa. Ejemplo de datos obtenidos")
        for row in results:
            print(row)
    else:
        print("No se obtuvieron resultados o hubo un error en la consulta")
    db.close()
def generate_report():
    """
    Ejecuta la generación manual de un reporte.
    """
    from reports.generator import ReportGenerator
    report = ReportGenerator()
    report.create_sales_reports()

def schedule_report():
    """
    Programa la ejecución automática de reportes.
    """

    print("Programador de reportes inciandose...")
    logging.info("Programador inciado")
    print("Los reportes se ejecutarán automáticamente según la programación definida.")

def show_menu():
    """
    Muestra las opciones disponibles en consola.
    """

    print("\n=== AUTO REPORT MANAGER ===")
    print("1 Probar conexión a la Base de Datos")
    print("2 Generar reporte manualmente")
    print("3 Programar ejecución automática")
    print("4 Salir")
    print("===========================")

def main():
    while True:
        show_menu()
        option = input("Selecciona una opción: ").strip()

        if option == "1":
            test_connection()
        elif option == "2":
            generate_report()
        elif option == "3":
            print("\n Iniciando programador automático")
            start_scheduler()
            break
        elif option == "4":
            print("Saliendo del sistema")
            sys.exit()
        else:
            print("Opción Inválida. Intenta de nuevo")

if __name__ == "__main__":
    print(f"AutoReportManager iniciado ({datetime.now().strftime('%Y-%m-%d %H:%M:%S')})")
    main()