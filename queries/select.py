from sqlalchemy import select
from engine import SessionLocal
from models import Book


def get_books():
    with SessionLocal() as session:
        # examples for result methods
        stmt = select(Book)

        # res = session.execute(stmt)  # Result

        # res = session.execute(stmt).all()  # Return all rows in a sequence.

        # res = session.execute(stmt).close()  # close this Result.

        # stmt = select(Book.id, Book.title)
        # res = session.execute(stmt).columns()  # only for Core for ORM use keys

        # res = session.execute(stmt).fetchall()  # A synonym for the Result.all() method.

        # res = session.execute(stmt).fetchmany(1)  # Fetch many rows with parameter.

        # res = session.execute(stmt).fetchone()  # Fetch one row.

        # res = session.execute(stmt).first()  # Fetch the first row or None if no row is present.

        # res = session.execute(stmt).freeze()  #  freeze the Result object.
        # session.close()

        # res = session.execute(stmt).keys()  #  Return an iterable view which yields the string keys that would be represented by each Row.

        # res = session.execute(stmt).mappings().all()  #  Apply a mappings filter to returned rows, returning an instance of MappingResult.

        # res = session.execute(stmt).merge()  # Merge this Result with other compatible result objects.

        # res = session.execute(stmt).one()  # Return exactly one row or raise an exception.

        # stmt = select(Book).where(Book.id == 1)
        # res = session.execute(stmt).one()  # Return exactly one row or raise an exception.

        # res = session.execute(stmt).one_or_none()  # Return at most one result or raise an exception.

        # res = session.execute(stmt).partitions(size=2)  # Iterate through sub-lists of rows of the size given.

        # res = session.execute(stmt).scalar()  # Fetch the first column of the first row, and close the result set.

        # res = session.execute(stmt).scalar_one()  # Return exactly one scalar result or raise an exception.

        # res = session.execute(stmt).scalar_one_or_none() # Return exactly one scalar result or None.

        # res = session.execute(stmt).scalars().all()  # Return a ScalarResult filtering object which will return single elements rather than Row objects.

        # res = session.execute(stmt).tuples().all()  # Apply a “typed tuple” typing filter to returned rows.

        # res = session.execute(stmt).scalars().unique().all()  # Apply unique filtering to the objects returned by this Result. (python level)

        res = session.execute(stmt).yield_per(1).scalars()  # Configure the row-fetching strategy to fetch num rows at a time.

        print(f"{res=}")


get_books()
