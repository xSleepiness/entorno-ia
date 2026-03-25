# Entorno Técnico Base: FastAPI + PostgreSQL + Docker + Render

## 1. Objetivo

Este repositorio prepara un entorno profesional para una solución de datos e inteligencia artificial en la nube, utilizando:

- Python 3.11
- FastAPI
- PostgreSQL
- Docker
- Render (Web Service + PostgreSQL)
- GitHub Actions (CI)

El alcance de este repositorio es la preparación del entorno técnico, no la implementación completa del producto final.

## 2. Estructura del proyecto

```text
entorno-ia/
├── .github/
│   └── workflows/
│       └── ci.yml
├── app/
│   ├── api/
│   │   └── routes/
│   │       └── health.py
│   ├── core/
│   │   └── config.py
│   ├── db/
│   │   └── database.py
│   ├── __init__.py
│   └── main.py
├── docs/
│   └── screenshots/
│       └── .gitkeep
├── tests/
│   └── test_health.py
├── .env.example
├── .gitignore
├── docker-compose.yml
├── Dockerfile
├── render.yaml
└── requirements.txt
```

## 3. Decisiones tecnológicas

1. **FastAPI**: framework moderno para APIs con alto rendimiento y documentación automática.
2. **PostgreSQL**: motor robusto, estándar para aplicaciones productivas orientadas a datos.
3. **SQLAlchemy + psycopg**: capa de acceso y validación de conexión a base de datos.
4. **Docker**: estandariza el entorno y evita problemas de diferencias locales.
5. **Render**: despliegue administrado de API y base de datos PostgreSQL.
6. **GitHub Actions**: validación continua de calidad mínima del código.

## 4. Requisitos previos

- Cuenta en GitHub
- Cuenta en Render
- Docker Desktop instalado
- Python 3.11+ (opcional si todo se ejecuta con Docker)

## 5. Configuración local

### 5.1 Clonar y preparar variables

1. Clona el repositorio.
2. Crea tu archivo `.env` a partir de `.env.example`.

```bash
cp .env.example .env
```

En Windows PowerShell puedes usar:

```powershell
Copy-Item .env.example .env
```

### 5.2 Ejecutar con Docker Compose

```bash
docker compose up --build
```

Servicios:

- API: `http://localhost:8000`
- Documentación Swagger: `http://localhost:8000/docs`
- PostgreSQL local: `localhost:5432`

### 5.3 Verificación de salud

`GET /health` retorna estado de API y de conexión a base de datos.

## 6. Configuración en Render

Este repositorio incluye `render.yaml` para blueprint de infraestructura.

### 6.1 Crear recursos

1. En Render, crea un nuevo Blueprint usando este repositorio.
2. Se aprovisionarán:
   - Un servicio PostgreSQL administrado.
   - Un Web Service para FastAPI.

### 6.2 Variables y conexión

El Web Service recibe `DATABASE_URL` desde el PostgreSQL de Render mediante `fromDatabase`.

### 6.3 Verificar despliegue

1. Espera que el build y deploy terminen en estado `Live`.
2. Abre la URL pública del servicio.
3. Verifica los endpoints:
   - `/`
   - `/health`
   - `/docs`

## 7. CI/CD con GitHub Actions

El flujo de trabajo en `.github/workflows/ci.yml` ejecuta:

- Instalación de dependencias
- Validación de sintaxis
- Ejecución de pruebas unitarias

Se activa en `push` y `pull_request` sobre la rama principal.

## 8. Evidencias solicitadas

Guardar capturas de pantalla en:

- `docs/screenshots/`

Sugerencias mínimas de evidencia:

1. Repositorio en GitHub con estructura final.
2. Servicio PostgreSQL creado en Render.
3. Web Service en estado `Live`.
4. Endpoint `/health` respondiendo correctamente.
5. Pipeline de GitHub Actions exitoso.

## 9. URL operativa

Registrar aquí la URL pública al finalizar despliegue:

- Web Service: `PENDIENTE_DE_COMPLETAR`

## 10. Trabajo futuro recomendado

- Gestión de migraciones con Alembic.
- Autenticación y autorización.
- Logging estructurado y observabilidad.
- Integración con servicios de IA y procesamiento de datos.
