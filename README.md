# Sneakers Agent Demo

Agente de ejemplo en Python que responde preguntas sobre una tienda de sneakers. Usa [Strands Agents](https://strandsagents.com/), un modelo local servido por Ollama y una base de datos SQLite.

## Requisitos

- Python 3.12 o posterior
- [uv](https://docs.astral.sh/uv/)
- [Ollama](https://ollama.com/) instalado y en ejecución
- El modelo `llama3.2` descargado en Ollama

## Instalación

Desde la raíz del proyecto:

```bash
uv sync
ollama pull llama3.2
```

El agente se conecta a Ollama en `http://localhost:11434`. Asegúrate de que Ollama esté ejecutándose antes de probarlo.

## Base de datos

El repositorio incluye `sneakers.shop.db` con datos de ejemplo. Para crear o volver a cargar la base de datos:

```bash
uv run db_creation.py
```

La tabla `sneakers` contiene estas columnas:

| Columna | Descripción |
| --- | --- |
| `sneaker_id` | Identificador del producto |
| `sneaker_name` | Nombre |
| `price_usd` | Precio en dólares |
| `size` | Talla |

Para usar otra ubicación para la base de datos, configura la variable de entorno `SNEAKERS_DB` con la ruta del archivo SQLite.

## Probar el agente

Desde la raíz del proyecto, ejecuta una pregunta indicando el ID de un producto:

```bash
uv run main.py
```

El agente puede consultar la tabla mediante la herramienta `ejecutar_consulta_sql`, diseñada para consultas `SELECT`.

## Estructura del proyecto

- `main.py`: configuración del agente, del modelo Ollama y del prompt.
- `tools.py`: herramienta de consulta de sneakers.
- `db.py`: acceso a la base de datos SQLite.
- `sneakers.shop.db`: base de datos de ejemplo.
- `sqlite3/db_creation.py`: creación y carga de datos de ejemplo.

## Limitaciones

Este proyecto es una demo local; no incluye una interfaz web ni una conversación interactiva continua. El modelo y el agente deben ejecutarse localmente con Ollama.