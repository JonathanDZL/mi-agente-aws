# tools.py
from strands import tool
import json


@tool
def estimar_costo_lambda(
    invocaciones_mes: int,
    duracion_ms: int,
    memoria_mb: int
) -> str:
    """
    Estima el costo mensual de AWS Lambda basado en invocaciones, duracion y memoria.
    El primer millon de invocaciones es gratuito cada mes.

    Args:
        invocaciones_mes: numero total de invocaciones por mes
        duracion_ms: duracion promedio de cada invocacion en milisegundos
        memoria_mb: memoria asignada a la funcion Lambda en MB (128 a 10240)
    """
    costo_por_solicitud = 0.0000002
    gb_seg = (memoria_mb / 1024) * (duracion_ms / 1000) * invocaciones_mes
    costo_computo = gb_seg * 0.0000166667
    invocaciones_facturables = max(0, invocaciones_mes - 1_000_000)
    costo_solicitudes = invocaciones_facturables * costo_por_solicitud
    total = costo_computo + costo_solicitudes

    return json.dumps({
        "invocaciones": invocaciones_mes,
        "gb_segundos": round(gb_seg, 2),
        "costo_computo_usd": round(costo_computo, 4),
        "costo_solicitudes_usd": round(costo_solicitudes, 4),
        "total_estimado_usd": round(total, 4),
        "nota": "El primer millon de invocaciones es gratuito cada mes"
    }, ensure_ascii=False)


@tool
def recomendar_arquitectura(caso_uso: str) -> str:
    """
    Recomienda una arquitectura AWS para un caso de uso especifico.

    Args:
        caso_uso: tipo de aplicacion. Opciones: api_rest, streaming,
                  ml_inference, static_web, batch
    """
    arquitecturas = {
        "api_rest": (
            "API Gateway + Lambda + DynamoDB + Cognito (auth)\n"
            "  - API Gateway maneja el enrutamiento HTTP\n"
            "  - Lambda ejecuta la logica sin servidores\n"
            "  - DynamoDB provee base de datos NoSQL escalable\n"
            "  - Cognito gestiona autenticacion de usuarios"
        ),
        "streaming": (
            "Kinesis Data Streams + Lambda + S3 + Athena\n"
            "  - Kinesis ingiere datos en tiempo real\n"
            "  - Lambda procesa cada batch de eventos\n"
            "  - S3 almacena el data lake\n"
            "  - Athena permite consultas SQL sobre S3"
        ),
        "ml_inference": (
            "API Gateway + Lambda + Bedrock / SageMaker Endpoint\n"
            "  - API Gateway expone el endpoint de inferencia\n"
            "  - Lambda orquesta la llamada al modelo\n"
            "  - Bedrock para LLMs, SageMaker para modelos propios"
        ),
        "static_web": (
            "S3 + CloudFront + Route53 + ACM\n"
            "  - S3 almacena los archivos estaticos (HTML, CSS, JS)\n"
            "  - CloudFront distribuye contenido globalmente (CDN)\n"
            "  - Route53 gestiona el dominio DNS\n"
            "  - ACM provee certificado SSL gratuito"
        ),
        "batch": (
            "S3 (trigger) + Lambda o AWS Batch + DynamoDB + SNS\n"
            "  - S3 dispara el procesamiento al subir archivos\n"
            "  - Lambda para jobs cortos, AWS Batch para largos\n"
            "  - DynamoDB guarda el estado y resultados\n"
            "  - SNS notifica al finalizar el procesamiento"
        ),
    }

    clave = caso_uso.lower().replace(" ", "_")
    if clave in arquitecturas:
        return f"Arquitectura recomendada para '{caso_uso}':\n{arquitecturas[clave]}"
    return (
        f"Caso de uso '{caso_uso}' no reconocido.\n"
        f"Opciones disponibles: {list(arquitecturas.keys())}"
    )


@tool
def buscar_servicio_aws(categoria: str) -> str:
    """
    Lista los principales servicios de AWS agrupados por categoria.

    Args:
        categoria: categoria de servicio. Opciones: compute, storage,
                   database, ai, networking, security, devops
    """
    catalogo = {
        "compute": [
            "EC2 — Maquinas virtuales en la nube (IaaS)",
            "Lambda — Funciones serverless, pago por ejecucion",
            "ECS — Contenedores Docker gestionados",
            "EKS — Kubernetes gestionado por AWS",
            "Fargate — Contenedores sin gestionar servidores",
        ],
        "storage": [
            "S3 — Almacenamiento de objetos, durabilidad 99.999999999%",
            "EBS — Discos de bloque para EC2",
            "EFS — Sistema de archivos compartido NFS",
            "Glacier — Archivado de largo plazo a bajo costo",
        ],
        "database": [
            "RDS — Bases de datos SQL gestionadas (MySQL, PostgreSQL, etc.)",
            "DynamoDB — Base de datos NoSQL clave-valor, milisegundos de latencia",
            "Aurora — SQL serverless, compatible con MySQL y PostgreSQL",
            "ElastiCache — Cache en memoria (Redis / Memcached)",
            "Redshift — Data warehouse para analitica",
        ],
        "ai": [
            "Bedrock — Acceso a LLMs (Claude, Llama, Titan) via API",
            "SageMaker — Plataforma completa de Machine Learning",
            "Rekognition — Vision por computadora (imagenes y video)",
            "Textract — Extraccion de texto e informacion de documentos",
            "Comprehend — Procesamiento de lenguaje natural (NLP)",
        ],
        "networking": [
            "VPC — Red privada virtual aislada en AWS",
            "CloudFront — CDN global de baja latencia",
            "Route 53 — DNS gestionado con health checks",
            "ALB / NLB — Balanceadores de carga de aplicacion y red",
            "API Gateway — Creacion y gestion de APIs REST y WebSocket",
        ],
        "security": [
            "IAM — Gestion de identidades y permisos",
            "KMS — Gestion de claves de cifrado",
            "WAF — Firewall para aplicaciones web",
            "Shield — Proteccion contra DDoS",
            "Secrets Manager — Almacenamiento seguro de credenciales",
        ],
        "devops": [
            "CodePipeline — CI/CD completamente gestionado",
            "CodeBuild — Compilacion y pruebas en la nube",
            "CloudFormation — Infraestructura como codigo (IaC)",
            "CDK — Infraestructura como codigo con Python/TypeScript",
            "CloudWatch — Monitoreo, logs y alertas",
        ],
    }

    cat = categoria.lower()
    if cat not in catalogo:
        return f"Categoria '{categoria}' no encontrada.\nCategorias disponibles: {list(catalogo.keys())}"

    servicios = "\n".join(f"  • {s}" for s in catalogo[cat])
    return f"Servicios AWS — {cat.upper()}:\n{servicios}"


@tool
def comparar_instancias_ec2(instancia_a: str, instancia_b: str) -> str:
    """
    Compara dos tipos de instancias EC2 mostrando vCPUs, RAM y precio por hora aproximado.

    Args:
        instancia_a: primer tipo de instancia EC2 (ej: t3.micro, t3.small, t3.medium)
        instancia_b: segundo tipo de instancia EC2 para comparar
    """
    instancias = {
        "t3.micro":   {"vcpus": 2,  "ram_gb": 1,    "precio_hora": 0.0104, "uso": "Dev/test, apps de bajo trafico"},
        "t3.small":   {"vcpus": 2,  "ram_gb": 2,    "precio_hora": 0.0208, "uso": "Apps web pequenas, microservicios"},
        "t3.medium":  {"vcpus": 2,  "ram_gb": 4,    "precio_hora": 0.0416, "uso": "Apps web medianas, CI/CD runners"},
        "t3.large":   {"vcpus": 2,  "ram_gb": 8,    "precio_hora": 0.0832, "uso": "Bases de datos pequenas, APIs"},
        "t3.xlarge":  {"vcpus": 4,  "ram_gb": 16,   "precio_hora": 0.1664, "uso": "Aplicaciones empresariales"},
        "t3.2xlarge": {"vcpus": 8,  "ram_gb": 32,   "precio_hora": 0.3328, "uso": "Workloads de alta concurrencia"},
        "m5.large":   {"vcpus": 2,  "ram_gb": 8,    "precio_hora": 0.096,  "uso": "Uso general, balance CPU/RAM"},
        "m5.xlarge":  {"vcpus": 4,  "ram_gb": 16,   "precio_hora": 0.192,  "uso": "Uso general de alto rendimiento"},
        "c5.large":   {"vcpus": 2,  "ram_gb": 4,    "precio_hora": 0.085,  "uso": "Compute-intensive, HPC"},
        "r5.large":   {"vcpus": 2,  "ram_gb": 16,   "precio_hora": 0.126,  "uso": "Memory-intensive, caches grandes"},
    }

    a = instancia_a.lower()
    b = instancia_b.lower()
    errores = []

    if a not in instancias:
        errores.append(f"'{instancia_a}' no encontrada.")
    if b not in instancias:
        errores.append(f"'{instancia_b}' no encontrada.")
    if errores:
        disponibles = list(instancias.keys())
        return f"Error: {' '.join(errores)}\nInstancias disponibles: {disponibles}"

    da = instancias[a]
    db = instancias[b]
    diferencia_precio = ((db["precio_hora"] - da["precio_hora"]) / da["precio_hora"]) * 100

    resultado = {
        "comparacion": {
            instancia_a: da,
            instancia_b: db,
        },
        "diferencia_precio_pct": round(diferencia_precio, 1),
        "costo_mensual_estimado": {
            instancia_a: round(da["precio_hora"] * 730, 2),
            instancia_b: round(db["precio_hora"] * 730, 2),
        },
        "recomendacion": (
            f"{instancia_a} es mas economica ({diferencia_precio:.1f}% mas barata). "
            f"Elige {instancia_b} si necesitas mas recursos."
            if da["precio_hora"] < db["precio_hora"]
            else f"{instancia_b} es mas economica. Elige {instancia_a} si necesitas los recursos extra."
        ),
    }
    return json.dumps(resultado, ensure_ascii=False, indent=2)
