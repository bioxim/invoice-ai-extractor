import os
import json
import pandas as pd
from pathlib import Path
from dotenv import load_dotenv
from google import genai
from pydantic import BaseModel, Field

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# 1. Definimos la estructura exacta que queremos extraer (Structured Outputs)
class DatosFactura(BaseModel):
    fecha: str = Field(description="Fecha de emisión en formato YYYY-MM-DD")
    proveedor: str = Field(description="Nombre o razón social del emisor")
    identificacion_fiscal: str = Field(description="CNPJ, CUIT o Tax ID del emisor")
    moneda: str = Field(description="Código de moneda (BRL, USD, ARS, EUR)")
    monto_total: float = Field(description="Valor total de la factura")
    categoria: str = Field(description="Categoría del gasto: Servicios, Insumos, Logística, Software u Otros")
    resumen_items: str = Field(description="Breve descripción de lo facturado")

def procesar_facturas(carpeta_entrada: str = "facturas", archivo_salida: str = "reporte_gastos.csv"):
    resultados = []
    ruta_carpeta = Path(carpeta_entrada)
    
    for archivo in ruta_carpeta.iterdir():
        if archivo.suffix.lower() in [".pdf", ".jpg", ".jpeg", ".png"]:
            print(f"Procesando: {archivo.name}...")
            
            # Subimos el archivo a la API de Gemini
            documento = client.files.upload(file=archivo)
            
            prompt = (
                "Analizá este comprobante o factura y extraé los datos solicitados con precisión. "
                "Si algún dato no figura en el documento, indicá 'No especificado'."
            )
            
            response = client.models.generate_content(
                model="gemini-3.8-flash",
                contents=[documento, prompt],
                config={
                    "response_mime_type": "application/json",
                    "response_schema": DatosFactura,
                },
            )
            
            datos = json.loads(response.text)
            datos["archivo_origen"] = archivo.name
            resultados.append(datos)
            
            # Borramos el archivo temporal de la nube por privacidad
            client.files.delete(name=documento.name)

    if resultados:
        df = pd.DataFrame(resultados)
        df.to_csv(archivo_salida, index=False, encoding="utf-8-sig")
        print(f"\n¡Listo! Se procesaron {len(resultados)} facturas. Guardado en '{archivo_salida}'.")
    else:
        print("No se encontraron archivos PDF o imágenes en la carpeta 'facturas'.")

if __name__ == "__main__":
    procesar_facturas()