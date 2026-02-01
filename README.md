AppMovies API
Descripción general
AppMovies API es una aplicación backend desarrollada en Python con FastAPI que permite consultar información de películas en tiempo real mediante el consumo de una API externa (OMDb API).
El proyecto fue desarrollado como parte de un taller práctico cuyo objetivo principal es aprender a consumir APIs externas usando una API Key, aplicar una arquitectura por capas y manejar correctamente las respuestas y errores provenientes de servicios externos.
La API permite buscar películas por su título y devuelve información relevante como nombre, año, tipo y póster.
________________________________________
Objetivo del proyecto
•	Consumir una API externa utilizando una API Key.
•	Implementar una arquitectura backend organizada (controllers, services, clients, dtos).
•	Manejar variables de entorno mediante un archivo .env.
•	Exponer endpoints REST documentados automáticamente con Swagger.
•	Retornar información estructurada y entendible para el usuario.
________________________________________
Arquitectura del proyecto
El proyecto está organizado siguiendo una arquitectura por capas:
•	Controllers: gestionan las rutas y peticiones HTTP.
•	Services: contienen la lógica de negocio.
•	Clients: se encargan de consumir la API externa (OMDb).
•	DTOs: definen la estructura de los datos que se retornan.
•	Config: configuración general del proyecto y variables de entorno.
Esta separación permite un código más limpio, mantenible y fácil de escalar.
________________________________________
________________________________________
API externa utilizada
•	Nombre: OMDb API (Open Movie Database)
•	Tipo: API REST
•	Autenticación: API Key
•	URL base: http://www.omdbapi.com/
La API permite consultar información de películas, series y episodios usando diferentes parámetros de búsqueda.
________________________________________
Configuración del entorno
Crear y activar entorno virtual
python -m venv venv
venv\Scripts\activate
________________________________________
Instalar dependencias
pip install -r requirements.txt
________________________________________
________________________________________
Ejecución del proyecto
Para iniciar el servidor:
uvicorn main:app --reload
El backend estará disponible en:
http://127.0.0.1:8000
________________________________________
Documentación (Swagger)
FastAPI genera automáticamente la documentación interactiva en:
http://127.0.0.1:8000/docs
Desde allí se pueden probar los endpoints sin necesidad de herramientas externas.
________________________________________
Endpoint principal
Buscar películas por título
GET /movies/search
Parámetros:
•	title (string): título de la película a buscar.
Ejemplo de uso:
/movies/search?title=Batman
Respuesta:
[
  {
    "title": "Batman Begins",
    "year": "2005",
    "imdb_id": "tt0372784",
    "movie_type": "movie",
    "poster": "https://..."
  }
]
________________________________________
Manejo de errores
La aplicación valida:
•	Errores de conexión con la API externa.
•	API Key inválida o no activada.
•	Películas no encontradas.
Los errores se manejan desde la capa client y se propagan de forma controlada hacia el controlador.
________________________________________
Conclusión
Este proyecto permitió aplicar conceptos clave del desarrollo backend como el consumo de APIs externas, el uso de variables de entorno, el manejo de errores y la organización del código en capas.
Además, se logró integrar una API real utilizada en producción, lo que aporta una experiencia más cercana a escenarios reales del desarrollo de software.
________________________________________
Autor
Daniel Andrade
Estudiante de Ingeniería de Sistemas
