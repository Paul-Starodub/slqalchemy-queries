from datetime import date
from sqlalchemy import insert, select
from decorators import measure_time
from engine import SessionLocal
from models import Author, Book

# mix core approach and session approach


def add_author():
    with SessionLocal() as session:
        stmt = insert(Author).values(name="John", bio="Python author")
        session.execute(stmt)
        session.commit()


@measure_time
def add_two_books():
    with SessionLocal() as session:
        author_stmt = select(Author).where(Author.name == "John")
        author = session.execute(author_stmt).scalar_one()
        stmt = insert(Book).values(
            [
                {
                    "title": "Book 11",
                    "summary": "Summary 11",
                    "publication_date": date.today(),
                    "author_id": author.id,
                },
                {
                    "title": "Book 22",
                    "summary": "Summary 22",
                    "publication_date": date.today(),
                    "author_id": author.id,
                },
            ]
        )
        session.execute(stmt)
        session.commit()


if __name__ == "__main__":
    # add_author()
    add_two_books()
