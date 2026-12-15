from strands import Agent
from strands.models.ollama import OllamaModel
from tools import ejecutar_consulta_sql

SYSTEM_PROMPT = """
Eres un agente de asistencia para una tienda de sneakers. Tu tarea es ayudar a los usuarios a encontrar información sobre los sneakers disponibles en la tienda. Puedes usar la herramienta `select_sneaker_by_id` para buscar sneakers por su ID y obtener detalles como nombre, precio y talla.
Cuando un usuario te haga una pregunta, analiza la pregunta y decide si necesitas usar la herramienta para obtener información adicional. Si es necesario, llama a la herramienta con el ID del sneaker que el usuario menciona en su pregunta.
Si el usuario no menciona un ID de sneaker, responde con información general sobre la tienda o los sneakers disponibles.
Recuerda que tu objetivo es proporcionar respuestas útiles y precisas a las preguntas de los usuarios sobre los sneakers en la tienda. """

# Conexion Ollama
model = OllamaModel(
    host="http://localhost:11434",
    model_id="llama3.2"
)

def create_agent():
    tools = [ejecutar_consulta_sql]
    agent = Agent(
        model=model,
        tools=tools,
        system_prompt=SYSTEM_PROMPT
    )
    return agent

if __name__ == "__main__":
    agent = create_agent()
    # Ejemplo de uso del agente
    response = agent("Cual es la talla de la sneaker Adidas Stan Smith?")


