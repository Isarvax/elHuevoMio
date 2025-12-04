# Dockerfile simple para ejecutar la API con uvicorn
FROM python:3.11-slim

WORKDIR /app

# Copiamos todos los archivos
COPY . /app

# Instalar dependencias
RUN pip install --no-cache-dir -r requirements.txt

# Puerto por defecto (Render inyecta $PORT)
EXPOSE 10000
ENV PORT=10000

# Usamos shell form para expandir ${PORT}
ENTRYPOINT ["sh", "-c", "uvicorn app.main:app --host 0.0.0.0 --port ${PORT}"]