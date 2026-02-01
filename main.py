from fastapi import FastAPI
from controllers.movie_controller import router as movie_router

app = FastAPI(
    title= "API de peliculas",
    descripcion="API para consultar peliculas usando OMDb API",
    version="1.0.0"
)

app.include_router(movie_router)

@app.get("/")
def root():
    return {"massage": "Funcionando de forma correcta"}