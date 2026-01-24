from datetime import date, datetime
from sqlalchemy import ForeignKey, func, Table, Column, Integer, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship
from base import Base, str_ten

book_tag_association_table = Table(
    "book_tag_association",
    Base.metadata,
    Column("id", Integer, primary_key=True),
    Column("book_id", ForeignKey("books.id"), primary_key=True),
    Column("tag_id", ForeignKey("tags.id"), primary_key=True),
    UniqueConstraint("book_id", "tag_id", name="unique_book_tag"),
)


class Author(Base):
    name: Mapped[str] = mapped_column(unique=True)
    bio: Mapped[str]

    books: Mapped[list["Book"]] = relationship(back_populates="author", cascade="all, delete-orphan")
    profile: Mapped["Profile"] = relationship(
        back_populates="author", uselist=False
    )  # one-to-one relationship (uselist isn't required because there is annotation)

    def __repr__(self) -> str:
        return f"<Author {self.name}>"


class Profile(Base):
    author_id: Mapped[int] = mapped_column(ForeignKey("authors.id"))
    bio: Mapped[str | None] = mapped_column(default=None)

    author: Mapped["Author"] = relationship(back_populates="profile")

    def __repr__(self) -> str:
        return f"<Profile {self.author_id} - {self.author_id}>"


class Book(Base):
    title: Mapped[str_ten]
    summary: Mapped[str]
    publication_date: Mapped[date]
    author_id: Mapped[int] = mapped_column(ForeignKey("authors.id"))
    genre_id: Mapped[int | None] = mapped_column(ForeignKey("genres.id", ondelete="SET NULL"))

    author: Mapped["Author"] = relationship(back_populates="books")
    tags: Mapped[list["Tag"]] = relationship(secondary="book_tag_association", back_populates="books")
    genre: Mapped["Genre"] = relationship(back_populates="books")

    def __repr__(self) -> str:
        return f"<Book {self.title}>"


class Tag(Base):
    name: Mapped[str_ten] = mapped_column(unique=True)
    description: Mapped[str | None]
    created_at: Mapped[datetime] = mapped_column(server_default=func.now(), default=datetime.now)
    books: Mapped[list["Book"]] = relationship(secondary="book_tag_association", back_populates="tags")

    def __repr__(self) -> str:
        return f"<Tag {self.name}>"


class Genre(Base):
    name: Mapped[str_ten] = mapped_column(unique=True)
    description: Mapped[str | None]
    books: Mapped[list["Book"]] = relationship(back_populates="genre")

    def __repr__(self) -> str:
        return f"<Genre {self.name}>"
