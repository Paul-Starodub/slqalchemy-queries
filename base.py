from typing import Annotated
from sqlalchemy import String
from sqlalchemy.orm import DeclarativeBase, declared_attr, Mapped, mapped_column

str_ten = Annotated[str, 10]


class Base(DeclarativeBase):
    __abstract__ = True
    type_annotation_map = {str_ten: String(10)}

    @classmethod
    @declared_attr.directive
    def __tablename__(cls) -> str:
        return f"{cls.__name__.lower()}s"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
