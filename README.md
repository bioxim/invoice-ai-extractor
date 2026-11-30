# Automated Invoice & Receipt AI Extractor

Solución de automatización de procesos administrativos (*Back-Office*) que lee facturas y comprobantes en PDF o imagen, extrae sus datos clave de forma estructurada mediante **Structured Outputs (Pydantic + LLM)** y genera un reporte consolidado listo para importar en sistemas contables o Google Sheets.

## Problema de negocio que resuelve
La carga manual de facturas de proveedores y comprobantes administrativos consume horas operativas y genera errores de tipeo. Este flujo automatiza la lectura, clasificación por categoría de gasto y exportación tabular en segundos.

## Stack Tecnológico
* **Python 3.13**
* **Google GenAI SDK (`google-genai`)** — Extracción multimodal nativa sobre PDF e imágenes.
* **Pydantic** — Validación estricta de esquema JSON (*Structured Outputs*).
* **Pandas** — Normalización y exportación a CSV (`UTF-8`).

## Estructura del Proyecto
```text
invoice-ai-extractor/
├── facturas/          # Carpeta de entrada para comprobantes (PDF, JPG, PNG)
├── extractor.py       # Pipeline principal de extracción y validación
├── requirements.txt   # Dependencias del proyecto
└── .env.example       # Plantilla de variables de entorno