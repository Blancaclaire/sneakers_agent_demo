from strands import tool

import db 

# @tool
# def select_sneaker_by_id(sneaker_id: str) -> str:
#     """Busca un sneaker por su ID y retorna sus datos como diccionario."""
#     sneaker = db.obtener_uno("SELECT sneaker_id, sneaker_name, price_usd, size FROM sneakers WHERE sneaker_id = ?", (sneaker_id,))

#     if sneaker is None:
#         validos = [s["sneaker_id"] for s in db.obtener_todos("SELECT sneaker_id FROM sneakers")]
#         return f"No existe el sneaker {sneaker_id}. IDs válidos: {validos}"

#     return f"{sneaker['sneaker_id']} — {sneaker['sneaker_name']} — ${sneaker['price_usd']} USD — Talla {sneaker['size']}"


@tool
def ejecutar_consulta_sql(query_sql: str) -> str:
    """Ejecuta una consulta SELECT de solo lectura en la tabla 'sneakers' 
    (columnas: sneaker_id, sneaker_name, price_usd, size)."""
    if not query_sql.strip().upper().startswith("SELECT"):
        return "Error: Solo se permiten consultas SELECT."
    resultados = db.obtener_todos(query_sql)
    return str(resultados)