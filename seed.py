"""Optional helper script to seed the flowers table with sample data.

Run once:  python seed.py
"""

from database import SessionLocal, engine, Base
from models import Flower

Base.metadata.create_all(bind=engine)

db = SessionLocal()

if db.query(Flower).count() == 0:
    sample_flowers = [
        Flower(name="Rose"),
        Flower(name="Tulip"),
        Flower(name="Sunflower"),
        Flower(name="Daisy"),
        Flower(name="Orchid"),
    ]
    db.add_all(sample_flowers)
    db.commit()
    print("Seeded 5 flowers into the database.")
else:
    print("Database already contains flowers. Skipping seed.")

db.close()
