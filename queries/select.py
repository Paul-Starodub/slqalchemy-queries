from sqlalchemy import select
from engine import SessionLocal
from models import Book


def get_books():
    with SessionLocal() as session:
        stmt = select(Book)
        res = session.execute(stmt).scalars().all()
        print(f"{res=}")


get_books()
