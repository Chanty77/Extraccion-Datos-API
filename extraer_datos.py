
import os
import requests
import json
import csv
from pathlib import Path
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()

# Configuración de rutas
BASE_DIR = Path(__file__).resolve().parent
API_URL = os.getenv("API_URL")

DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)

OUTPUT_JSON = DATA_DIR / "data_extracted.json"
OUTPUT_CSV = DATA_DIR / "data_extracted.csv"


def validar_datos(datos):
    """
    Verifica que la respuesta de la API tenga
    la estructura y los campos esperados.
    """

    if not isinstance(datos, list):
        raise ValueError("La respuesta debe ser una lista.")

    if not datos:
        raise ValueError("La API no devolvió registros.")

    datos_limpios = []

    for posicion, item in enumerate(datos):

        if not isinstance(item, dict):
            raise ValueError(
                f"El registro {posicion} no es un objeto JSON."
            )

        campos = ["userId", "id", "title"]

        for campo in campos:
            if campo not in item:
                raise ValueError(
                    f"Falta el campo '{campo}' en el registro {posicion}."
                )

        if type(item["userId"]) is not int:
            raise ValueError(
                f"userId inválido en el registro {posicion}."
            )

        if type(item["id"]) is not int:
            raise ValueError(
                f"id inválido en el registro {posicion}."
            )

        if not isinstance(item["title"], str) or not item["title"].strip():
            raise ValueError(
                f"title inválido en el registro {posicion}."
            )

        datos_limpios.append({
            "userId": item["userId"],
            "id": item["id"],
            "title": item["title"].strip()
        })

    return datos_limpios


def guardar_json(datos):
    with open(OUTPUT_JSON, "w", encoding="utf-8") as archivo:
        json.dump(datos, archivo, ensure_ascii=False, indent=4)


def guardar_csv(datos):
    campos = ["userId", "id", "title"]

    with open(OUTPUT_CSV, "w", newline="", encoding="utf-8-sig") as archivo:
        escritor = csv.DictWriter(archivo, fieldnames=campos)
        escritor.writeheader()
        escritor.writerows(datos)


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

        # Validar y transformar los datos
        datos_limpios = validar_datos(datos)

        # Almacenar en JSON y CSV
        guardar_json(datos_limpios)
        guardar_csv(datos_limpios)

        print("Extracción realizada correctamente.")
        print("Registros obtenidos:", len(datos_limpios))
        print("Archivo JSON:", OUTPUT_JSON)
        print("Archivo CSV:", OUTPUT_CSV)

    except requests.exceptions.RequestException as error:
        print("Error en la conexión con la API:", error)

    except (ValueError, TypeError) as error:
        print("Error al validar o procesar los datos:", error)


if __name__ == "__main__":
    extraer_datos()
