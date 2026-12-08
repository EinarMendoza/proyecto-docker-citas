# 1. Imagen base oficial: Python 3.12 en versión "slim" (Debian reducido, más liviana)
FROM python:3.12-slim

# 2. Carpeta de trabajo dentro del contenedor
WORKDIR /app

# 3. Copiar primero solo las dependencias (aprovecha la caché de capas)
COPY app/requirements.txt .

# 4. Instalar las librerías dentro de la imagen (no en Ubuntu)
RUN pip install --no-cache-dir -r requirements.txt

# 5. Copiar el código de la aplicación
COPY app/ .

# 6. Crear y usar un usuario sin privilegios (seguridad)
RUN useradd --create-home appuser
USER appuser

# 7. Documentar el puerto interno donde escucha la app
EXPOSE 5000

# 8. Comando al iniciar: servidor Gunicorn escuchando en el puerto 5000
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "2", "app:app"]
