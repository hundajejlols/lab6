import json

from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from database import engine, get_db, Base
from models import Flower  # noqa: F401 – import so Base.metadata picks up the table
from schemas import FlowerSchema
from redis_client import redis_client
from flower_repository import fetch_all_flowers
from timing import log_execution_time

# Create tables on startup (for demo / lab purposes)
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Flowers Caching Lab")


@app.get("/flowers", response_model=list[FlowerSchema])
@log_execution_time(label="new")
def get_flowers(db: Session = Depends(get_db)):
    """GET /flowers – returns all flowers, using Redis as a cache layer."""

    # Step a: search for data in Redis
    cached = redis_client.get("flowers")

    if cached is not None:
        # Step b: cache HIT
        print("Data fetched from Redis Cache.")
        return json.loads(cached)

    # Step c: cache MISS
    print("Cache miss. Fetching data from Relational Database.")
    flowers = fetch_all_flowers(db)
    flowers_data = [FlowerSchema.model_validate(f).model_dump() for f in flowers]
    redis_client.set("flowers", json.dumps(flowers_data))
    return flowers_data


@app.get("/flowers/nocache", response_model=list[FlowerSchema])
@log_execution_time(label="nocache")
def get_flowers_nocache(db: Session = Depends(get_db)):
    """GET /flowers/nocache – always fetches from the relational database (no cache)."""
    print("Fetching data from Relational Database (no cache).")
    flowers = fetch_all_flowers(db)
    flowers_data = [FlowerSchema.model_validate(f).model_dump() for f in flowers]
    return flowers_data
