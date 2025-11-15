"""
Módulo de generación de reportes PDF para AutoReportManager.
Extrae datos desde SQL Server y crea un reporte profesional en PDF.
"""

import os
from datetime import datetime
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from db.connection import DataBaseConnection
from src.config import REPORT_OUTPUT_DIR, REPORT_TITILE
import logging

logging.basicConfig(filename="logs/app.log", level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")

class ReportGenerator():
    def __init__(self):
        self.db = DataBaseConnection()

    def create_sales_reports(self):
        """
        Genera un reporte de ventas en formato PDF.
        """

        try:
            print("Generando reporte de ventas")
            self.db.connect()

            #Ajustar según Base de Datos. 

            query = """
                SELECT TOP 10 
                ProductoID,
                NombreProducto,
                PrecioUnitario,
                Cantidad,
                (PrecioUnitario + Cantidad) AS Total
                FROM Ventas
                ORDER BY Total Desc
            """

            rows = self.db.execute_query(query)

            if not rows:
                print("No se encontraron datos para el reporte.")
                return
            filename = f"Reporte_Ventas_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
            filepath = os.path.join(REPORT_OUTPUT_DIR, filename)

            doc = SimpleDocTemplate(filepath, pagesize=letter)
            elements = []
            styles = getSampleStyleSheet()

            title = Paragraph(REPORT_TITILE, styles['Title'])
            date_str = datetime.now().strftime("%d/%m/%Y %H:%M")
            subtitle = Paragraph(f"Fecha de generación: {date_str}", styles['Normal'])
            elements.extend([title, subtitle, Spacer(1,12)])

            data = [["ID","Producto","Precio","Cantidad","Total"]]
            data.extend(rows)

            table = Table(data)
            table.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, 0), colors.lightblue),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
                ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('BOTTOMPADDING', (0, 0), (-1, 0), 10),
                ('GRID', (0, 0), (-1, -1), 1, colors.gray),]))
            
            elements.append(table)
            doc.build(elements)

            print(f"Reporte Generado con Éxito {filepath}")
            logging.info(f"Reporte PDF generado: {filepath}")


        except Exception as e:
            print(f"Error al generar el reporte: {e}")
            logging.error(f"Error al generar el reporte {e}")

        finally:
            self.db.close()