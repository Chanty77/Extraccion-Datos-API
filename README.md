# Extracción y Almacenamiento Seguro de Datos vía API

## Descripción del proyecto

Este proyecto permite realizar la extracción de datos desde una API pública mediante Python, procesar la información obtenida y almacenarla en formato JSON.

Se implementa un proceso ETL básico (Extract, Transform, Load), incorporando manejo de errores y configuración mediante variables de entorno.

## API utilizada

- **API:** JSONPlaceholder
- **Endpoint:** https://jsonplaceholder.typicode.com/posts
- **Tipo de datos:** Publicaciones (posts)
- **Registros obtenidos:** 100

## Tecnologías utilizadas

- Python 3
- Requests
- Python-dotenv
- JSON
- Git y GitHub

## Estructura del proyecto

```text
Extraccion-Datos-API/
│
├── data/
│   └── data_extracted.json
│
├── .env
├── .env.example
├── .gitignore
├── extraer_datos.py
├── requirements.txt
└── README.md
```

## Instalación

1. Clonar el repositorio:

```bash
git clone https://github.com/Chanty77/Extraccion-Datos-API.git
```

2. Instalar las dependencias:

```bash
py -m pip install -r requirements.txt
```

3. Crear un archivo `.env` a partir de `.env.example` y configurar la variable:

```text
API_URL=https://jsonplaceholder.typicode.com/posts
```

## Ejecución

Ejecutar el siguiente comando:

```bash
py extraer_datos.py
```

El script realiza la conexión con la API, obtiene los registros, selecciona los campos necesarios y genera el archivo:

`data/data_extracted.json`

## Manejo de errores

El proyecto contempla:

- Errores de conexión HTTP.
- Tiempo de espera de la solicitud.
- Respuestas HTTP incorrectas.
- Errores durante el procesamiento de los datos.
- Validación de la variable de entorno API_URL.

## Seguridad

Las variables de configuración se almacenan en `.env`, excluido del repositorio mediante `.gitignore`.

Se incluye `.env.example` como plantilla para facilitar la configuración del proyecto.

## Resultado

La ejecución fue exitosa, obteniendo 100 registros de la API y almacenándolos en formato JSON.

## Autor

Proyecto desarrollado como práctica de extracción y almacenamiento seguro de datos mediante API.