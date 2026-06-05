from sqlalchemy.orm import Session

from models import Flower


def fetch_all_flowers(db: Session) -> list[Flower]:
    """Fetch all flowers from the relational database."""
    return db.query(Flower).all()
