from sqlalchemy import Column, Integer, String

from database import Base


class Flower(Base):
    """Flower domain model mapped to the 'flowers' table."""

    __tablename__ = "flowers"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String, nullable=False)
