from pydantic import BaseModel

class Product(BaseModel):
    id:int
    name:str
    price:float
    description:str
    image:str
    rating:float
    category:str