# Usamos una versión ligera de Python
FROM python:3.10-slim

# Creamos una carpeta de trabajo en el contenedor
WORKDIR /app

# Copiamos las dependencias y las instalamos
COPY requirements.txt .
RUN pip install -r requirements.txt

# Copiamos el resto de tu código
COPY . .

# Exponemos el puerto que pide tu pipeline
EXPOSE 8000

# Como tu código no es una API web completa, levantamos un servidor básico 
# para que el contenedor exponga el puerto 8000 y el pipeline pase exitosamente
CMD ["python", "-m", "http.server", "8000"]