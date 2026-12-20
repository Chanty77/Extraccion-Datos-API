import os
import requests
import json
from pathlib import Path
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()

# Configuración de rutas
BASE_DIR = Path(__file__).resolve().parent
API_URL = os.getenv("API_URL")

DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)

OUTPUT_FILE = DATA_DIR / "data_extracted.json"


def extraer_datos():

    if not API_URL:
        print("Error: No se encontró API_URL en el archivo .env")
        return

    try:
        # Consultar la API
        response = requests.get(API_URL, timeout=10)
        response.raise_for_status()

        # Convertir respuesta a JSON
        datos = response.json()

        # Seleccionar y limpiar campos
        datos_limpios = [
            {
                "userId": item["userId"],
                "id": item["id"],
                "title": item["title"]
            }
            for item in datos
        ]

        # Guardar los datos extraídos
        with open(OUTPUT_FILE, "w", encoding="utf-8") as archivo:
            json.dump(datos_limpios, archivo, ensure_ascii=False, indent=4)

        print("Extracción realizada correctamente.")
        print("Registros obtenidos:", len(datos_limpios))
        print("Archivo generado:", OUTPUT_FILE)

    except requests.exceptions.RequestException as error:
        print("Error en la conexión con la API:", error)

    except (ValueError, KeyError, TypeError) as error:
        print("Error al procesar los datos:", error)


if __name__ == "__main__":
    extraer_datos()