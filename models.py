from pydantic import BaseModel
# we use pydantic base model because we need the data should me formated and also base modle helps and write cunstructer by its own

# we inherit the base modle so it apply to the products class


class Product(BaseModel):
    id: int
    name: str
    description: str
    price: float
    quantity: int
