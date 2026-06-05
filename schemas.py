from pydantic import BaseModel


class FlowerSchema(BaseModel):
    """Pydantic schema for serializing / deserializing Flower objects."""

    id: int
    name: str

    model_config = {"from_attributes": True}
