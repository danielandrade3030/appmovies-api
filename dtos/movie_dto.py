class MovieDTO:
    def __init__(self, title: str, year: str, imdb_id: str, movie_type: str, poster: str):
        self.title = title
        self.year = year
        self.imdb_id = imdb_id
        self.movie_type = movie_type
        self.poster = poster

    def to_dict(self):
        return{
            "titulo": self.title,
            "año": self.year,
            "imdb_id": self.imdb_id,
            "tipo": self.movie_type,
            "poster": self.poster
        }