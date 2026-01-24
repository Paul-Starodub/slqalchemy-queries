from sqlalchemy import select

from engine import SessionLocal
from models import Genre


def update_genre(genre_id: int = 1):
    with SessionLocal() as session:
        genre = session.get(Genre, genre_id)
        genre.name = "Poem*"
        session.commit()


def update_all_genres_description():
    with SessionLocal() as session:
        stmt = select(Genre)
        result = session.execute(stmt)
        genres = result.scalars().all()
        for genre in genres:  # slowly
            genre.description = "www"
        session.commit()


if __name__ == "__main__":
    # update_genre()
    update_all_genres_description()
