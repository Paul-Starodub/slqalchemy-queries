from datetime import date
from decorators import measure_time
from engine import SessionLocal
from models import Author, Profile, Book


def add_author():
    with SessionLocal() as session:
        author = Author(name="Samuel", bio="Django author", profile=Profile(bio="Profile biography"))
        session.add(author)
        # print(dir(session))
        session.commit()

@measure_time
def add_two_books():
    with SessionLocal() as session:
        author = session.get(Author, 1)
        book1 = Book(title="Book 13", summary="Summary 1", publication_date=date.today(), author=author)
        book2 = Book(title="Book 24", summary="Summary 2", publication_date=date.today(), author=author)
        session.add_all([book1, book2])
        session.commit()


if __name__ == "__main__":
    # add_author()
    add_two_books()
