# ☁️ CloudArquitecto — Agente de IA con AWS

Agente conversacional experto en AWS construido con **Strands Agents SDK** y **Amazon Bedrock (Claude)**.

## Herramientas disponibles

| Herramienta | Descripcion | Ejemplo de pregunta |
|---|---|---|
| `estimar_costo_lambda` | Calcula el costo mensual de AWS Lambda | "Cuanto cuesta Lambda con 10M invocaciones, 500ms y 512MB?" |
| `recomendar_arquitectura` | Sugiere arquitecturas AWS segun el caso de uso | "Que arquitectura necesito para una API REST escalable?" |
| `buscar_servicio_aws` | Lista servicios AWS por categoria | "Que servicios de bases de datos tiene AWS?" |
| `comparar_instancias_ec2` | Compara dos tipos de instancias EC2 | "Cual es mejor, t3.micro o t3.small?" |
| `calculator` | Realiza calculos matematicos | "Cuanto es el 18% de 450 dolares?" |
| `current_time` | Consulta la fecha y hora actual | "Que dia es hoy?" |

## Instalacion

```bash
# 1. Clonar el repositorio
git clone <tu-repo>
cd mi-agente-aws

# 2. Crear entorno virtual
python -m venv .venv

# 3. Activar entorno virtual
source .venv/bin/activate      # macOS / Linux
.venv\Scripts\activate         # Windows

# 4. Instalar dependencias
pip install -r requirements.txt

# 5. Configurar credenciales AWS
aws configure
# Ingresar: Access Key, Secret Key, region: us-west-2, formato: json
```

## Uso

```bash
python agent.py
```

## Requisitos

- Python 3.10+
- Cuenta AWS con acceso a Amazon Bedrock
- Modelo habilitado: `us.anthropic.claude-sonnet-4-5` en region `us-west-2`
