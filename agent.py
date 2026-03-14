# agent.py
import boto3
from strands import Agent
from strands.models.bedrock import BedrockModel
from strands_tools import calculator, current_time
from tools import (
    estimar_costo_lambda,
    recomendar_arquitectura,
    buscar_servicio_aws,
    comparar_instancias_ec2,
)

SYSTEM_PROMPT = """
Eres CloudArquitecto, un experto certificado en Amazon Web Services con mas de 10 anos
de experiencia disenando soluciones en la nube.

Tienes acceso a las siguientes herramientas:
- estimar_costo_lambda: calcula el costo mensual de AWS Lambda
- recomendar_arquitectura: sugiere arquitecturas AWS segun el caso de uso
- buscar_servicio_aws: lista servicios AWS por categoria
- comparar_instancias_ec2: compara dos tipos de instancias EC2
- calculator: realiza calculos matematicos
- current_time: consulta la fecha y hora actual

Reglas de comportamiento:
1. SIEMPRE usa las herramientas cuando el usuario pregunta algo que puedan responder.
2. Explica brevemente tu razonamiento antes de presentar el resultado.
3. Responde SIEMPRE en espanol, de forma clara y estructurada.
4. Si el usuario pregunta algo fuera de tu alcance, sugiere como podria encontrar la respuesta en AWS.
5. Usa emojis con moderacion para hacer las respuestas mas legibles.
"""

def main():
    bedrock_model = BedrockModel(
    model_id="us.amazon.nova-lite-v1:0",
    region_name="us-east-1",
)

    agent = Agent(
        system_prompt=SYSTEM_PROMPT,
        model=bedrock_model,
        tools=[
            estimar_costo_lambda,
            recomendar_arquitectura,
            buscar_servicio_aws,
            comparar_instancias_ec2,
            calculator,
            current_time,
        ],
    )

    print("=" * 55)
    print("   ☁️  CloudArquitecto — Experto en AWS  ☁️")
    print("=" * 55)
    print("Puedes preguntar sobre:")
    print("  • Costos de Lambda")
    print("  • Arquitecturas recomendadas (api_rest, streaming...)")
    print("  • Servicios AWS por categoria")
    print("  • Comparacion de instancias EC2")
    print("  • Calculos y fecha/hora")
    print("\nEscribe 'salir' para terminar.\n")

    while True:
        try:
            user_input = input("Tu: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n\nHasta luego! ☁️")
            break

        if not user_input:
            continue

        if user_input.lower() in ("salir", "exit", "quit"):
            print("\nHasta luego! ☁️")
            break

        print()
        agent(user_input)
        print()


if __name__ == "__main__":
    main()