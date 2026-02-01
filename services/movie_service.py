from clients.movie_client import MovieClient
from dtos.movie_dto import MovieDTO

class MovieService:

    @staticmethod
    def search_movies(title: str):
        data = MovieClient.search_movies(title)

        movies = []

        for item in data.get("Search", []):
            movie = MovieDTO(
                title=item.get("Title"),
                year=item.get("Year"),
                imdb_id=item.get("imdbID"),
                movie_type=item.get("Type"),
                poster=item.get("Poster")
            )
            movies.append(movie.to_dict())

        return movies
