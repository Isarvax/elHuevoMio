```markdown
# Notes API (FastAPI) — Microservicio ejemplo

Proyecto mínimo con:
- FastAPI
- Pruebas con pytest
- Dockerfile listo para desplegar en Render (o cualquier servicio que use Docker)

Estructura:
- app/: código de la aplicación
- tests/: tests con pytest
- Dockerfile, render.yaml: despliegue

Endpoints:
- GET /                 -> health
- POST /notes           -> crear nota { "title", "content" }
- GET /notes            -> listar notas
- GET /notes/{id}       -> obtener nota
- PUT /notes/{id}       -> actualizar nota (title, content opcionales)
- DELETE /notes/{id}    -> eliminar nota

Ejecutar localmente (sin Docker):
1. Crear y activar un virtualenv (opcional).
   python -m venv .venv
   .\.venv\Scripts\Activate

2. Instalar dependencias:
   python -m pip install --upgrade pip
   python -m pip install -r requirements.txt

3. Ejecutar:
   python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

4. Documentación automática:
   - OpenAPI (Swagger UI): http://localhost:8000/docs
   - Redoc: http://localhost:8000/redoc

Probar con pytest:
    python -m pytest -q

Desplegar en Render (resumen):
1. Sube el repo a GitHub con estos archivos.
2. En Render crea un nuevo "Web Service" y selecciona "Docker".
3. Apunta a tu repo + rama; Render usará el Dockerfile y la variable PORT.
4. Render expondrá la URL pública del servicio.

Notas:
- El almacenamiento es en memoria (volátil). Para producción cambia a una base de datos (SQLite/Postgres).
- Ejemplo intencionalmente simple para facilitar comprensión y tests.
```