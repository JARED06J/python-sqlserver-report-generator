# 🧾 AutoReportManager

Sistema automatizado para generar reportes de ventas desde una base de datos y enviarlos en formato PDF.

## 🚀 Características
- Conexión a base de datos SQL Server.
- Generación de reportes PDF con `ReportLab`.
- Programación automática con `APScheduler`.
- Logging profesional con `logging`.
- Reportes almacenados con nombres dinámicos según fecha.

## ⚙️ Configuración
Edita `config.py` para definir:
- Datos de conexión.
- Hora de ejecución del scheduler.
- Rutas de logs y reportes.

## 🧠 Estructura del proyecto

AutoReportManager/
├── config.py
├── main.py
├── logs/
│ └── app.log
├── reports/
│ ├── generator.py
│ └── output/
├── scheduler/
│ └── auto_report.py

## 💼 Tecnologías usadas
- Python 3.x
- APScheduler
- ReportLab
- SQL Server
- Logging nativo

## 🕒 Ejecución automática
El sistema genera reportes diarios a la hora definida en `config.py`.

## 📸 Ejemplo de salida
`reports/output/Reporte_Ventas_2025-11-12_08-00.pdf`

