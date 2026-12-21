# Extracción y Almacenamiento Seguro de Datos vía API

## 1. Descripción del proyecto

Este proyecto consiste en desarrollar un proceso de extracción de datos desde una API pública utilizando Python.

Se implementa un flujo ETL (Extract, Transform, Load) que permite obtener información, validar su estructura, seleccionar los campos relevantes y almacenar los resultados en formatos JSON y CSV.

El objetivo es aplicar buenas prácticas de programación, manejo de errores, configuración mediante variables de entorno y almacenamiento estructurado de datos.

## 2. API utilizada

- **API:** JSONPlaceholder
- **Endpoint:** https://jsonplaceholder.typicode.com/posts
- **Método HTTP:** GET
- **Tipo de información:** Publicaciones (posts)
- **Registros obtenidos:** 100

## 3. Tecnologías utilizadas

- Python 3
- Requests: solicitudes HTTP a la API.
- Python-dotenv: gestión de variables de entorno.
- JSON: almacenamiento de datos estructurados.
- CSV: almacenamiento tabular.
- Pathlib: administración de rutas.
- Git y GitHub: control de versiones y publicación.

## 4. Estructura del proyecto

```text
Extraccion-Datos-API/
│
├── data/
│   ├── data_extracted.json
│   └── data_extracted.csv
│
├── .env
├── .env.example
├── .gitignore
├── extraer_datos.py
├── requirements.txt
└── README.md
```

## 5. Instalación y configuración

### Clonar el repositorio

```bash
git clone https://github.com/Chanty77/Extraccion-Datos-API.git
```

### Instalar dependencias

```bash
py -m pip install -r requirements.txt
```

### Configurar variables de entorno

Crear un archivo `.env` en la raíz del proyecto con el siguiente contenido:

```text
API_URL=https://jsonplaceholder.typicode.com/posts
```

Se incluye `.env.example` como plantilla de configuración.

## 6. Proceso de extracción y transformación

El script `extraer_datos.py` ejecuta las siguientes etapas:

1. Carga la configuración desde el archivo `.env`.
2. Realiza una solicitud HTTP GET a la API.
3. Verifica el estado de la respuesta.
4. Convierte la respuesta a formato JSON.
5. Valida la estructura y los tipos de datos recibidos.
6. Selecciona los campos `userId`, `id` y `title`.
7. Limpia espacios innecesarios en los títulos.
8. Guarda los resultados en JSON y CSV.

## 7. Validaciones y manejo de errores

Se incorporan controles para verificar:

- Que la respuesta sea una lista.
- Que la lista no esté vacía.
- Que cada registro sea un objeto JSON.
- Que existan los campos `userId`, `id` y `title`.
- Que `userId` e `id` sean números enteros.
- Que `title` sea una cadena de texto no vacía.
- Que la solicitud HTTP se complete correctamente.

También se utiliza un tiempo máximo de espera de 10 segundos para evitar solicitudes indefinidas.

## 8. Decisiones técnicas

### Selección de API pública

Se eligió JSONPlaceholder por ser una API pública y gratuita, que permite practicar solicitudes HTTP sin necesidad de autenticación ni claves privadas.

### Uso de variables de entorno

La dirección de la API se almacena en `.env`, evitando incluir configuraciones directamente en el código.

El archivo `.env` se excluye del repositorio mediante `.gitignore`, mientras que `.env.example` permite reproducir la configuración.

### Validación previa al almacenamiento

Se decidió validar todos los registros antes de generar los archivos de salida. De esta manera, se evita guardar información que no cumpla con la estructura esperada.

### Selección de campos

Se conservaron únicamente `userId`, `id` y `title` para generar una estructura más simple y enfocada en los datos requeridos.

### Exportación en dos formatos

Se eligieron JSON y CSV porque permiten distintos usos posteriores:

- JSON: conserva una estructura flexible y facilita el intercambio de datos.
- CSV: permite analizar la información en Excel, Power BI y Pandas.

### Uso de UTF-8 con BOM en CSV

Se utiliza `utf-8-sig` para mejorar la compatibilidad del archivo CSV con aplicaciones como Microsoft Excel, especialmente al trabajar con caracteres especiales.

## 9. Ejecución

Desde la terminal, ejecutar:

```bash
py extraer_datos.py
```

La ejecución genera automáticamente:

- `data/data_extracted.json`
- `data/data_extracted.csv`

## 10. Resultado obtenido

La ejecución del proceso fue exitosa:

- 100 registros obtenidos.
- Estructura validada.
- Campos seleccionados y transformados.
- Archivo JSON generado.
- Archivo CSV generado.

## 11. Seguridad

El proyecto utiliza `.env` para administrar la configuración y `.gitignore` para evitar publicar archivos privados, temporales o innecesarios.

No se requieren credenciales ni claves de API para utilizar JSONPlaceholder.

## 12. Posibles mejoras futuras

- Incorporar registros de ejecución (logging).
- Agregar pruebas automatizadas.
- Implementar validaciones más avanzadas.
- Incorporar almacenamiento en una base de datos.
- Automatizar la ejecución periódica de la extracción.

## Autor

Proyecto desarrollado como práctica de extracción, validación y almacenamiento seguro de datos mediante API.