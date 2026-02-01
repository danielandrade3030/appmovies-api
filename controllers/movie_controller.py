from fastapi import APIRouter, Query
from services.movie_service import MovieService

router = APIRouter(prefix="/movies", tags=["Movies"])

@router.get("/search")
def search_movies(title: str = Query(..., description="Título de la película")):
    return MovieService.search_movies(title)
