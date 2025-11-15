from apscheduler.schedulers.background import BackgroundScheduler
from datetime import datetime
from reports.generator import ReportGenerator
from src.config import SCHEDULER_HOUR, SCHEDULER_MINUTE
import time

def job_generate_report():
    """
    Tarea que genera reporte cada cierto tiempo.
    """

    print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] Ejecutando reporte automático...")

    try:
        report = ReportGenerator()
        report.create_sales_reports()
        print("Reporte Generado con Éxito")
    except Exception as e:
        print(f"Error durante la generación automática: {e}")

def start_scheduler():
    """
    Inicia el programador en segundo plano.
    """

    scheduler = BackgroundScheduler()
    scheduler.add_job(job_generate_report, 'cron', hour=SCHEDULER_HOUR, minute=SCHEDULER_MINUTE)
    scheduler.start()

    print("Scheduler Iniciado. Generando reportes cada minuto")

    try:
        while True:
            time.sleep(10)
    except(KeyboardInterrupt, SystemExit):
        scheduler.shutdown()
        print("Scheduler detenido")