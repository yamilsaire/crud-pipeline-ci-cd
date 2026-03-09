# Proyecto: CRUD de Productos con Pipeline CI/CD

Este proyecto implementa un sistema CRUD (Crear, Leer, Actualizar, Eliminar) de productos en Python 3, utilizando un archivo JSON como almacenamiento persistente. Además, incluye la automatización de pruebas y despliegue mediante GitHub Actions.

## ¿Cómo funciona el CRUD?
El sistema está contenido en el archivo `crud.py` y opera sobre `products.json`. Funciona de la siguiente manera:
* **Crear:** La función `create_product` recibe un diccionario con los datos del producto, lo añade a la lista y sobrescribe el JSON.
* **Leer:** La función `read_products` carga y retorna los datos directamente del archivo JSON.
* **Actualizar:** La función `update_product` busca un producto por su `id`, modifica sus valores y guarda los cambios.
* **Eliminar:** La función `delete_product` filtra la lista excluyendo el `id` indicado y guarda la nueva lista.

## ¿Cómo se ejecuta el pipeline?
El pipeline de CI/CD está configurado mediante GitHub Actions en el archivo `.github/workflows/ci.yml`. 
Se ejecuta de manera **automática** cada vez que se realiza un `push` o un `pull_request` hacia la rama `main`. 

El flujo de trabajo consta de dos trabajos (jobs) principales:
1. **build-test:** Descarga el código, instala las dependencias (`pytest`, `flake8`), realiza el análisis de calidad de código (linting) y ejecuta las pruebas unitarias.
2. **docker-deploy:** Una vez que el paso anterior es exitoso, construye una imagen de Docker con el código de la aplicación y ejecuta un contenedor exponiendo el puerto 8000, simulando el despliegue.

## Evidencia de ejecución exitosa
![Evidencia del Pipeline](AQUI_PONDRAS_TU_IMAGEN.png)