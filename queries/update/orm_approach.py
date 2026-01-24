from sqlalchemy import update
from engine import SessionLocal
from models import Genre

# mix core approach and session approach


def update_genre():
    with SessionLocal() as session:
        # examples for query builder
        stmt = (
            update(Genre)
            .values(name="Poem")
            .where(Genre.name == "Python")  # where is equivalent to filter
            # .filter(Genre.name == "Poem)")
            # .filter_by(name="Poem)")
        )
        session.execute(stmt)
        session.commit()


def update_all_genres_description():
    with SessionLocal() as session:
        stmt = update(Genre).values(description="Default genre description")  # quicly
        session.execute(stmt)
        session.commit()


if __name__ == "__main__":
    # update_genre()
    update_all_genres_description()
