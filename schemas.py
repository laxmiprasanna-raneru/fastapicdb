from pydantic import BaseModel

class CustomerCreate(BaseModel):
    name: str
    email: str
    phone: str
    city: str
    product_name: str


class CustomerResponse(CustomerCreate):
    id: int

    model_config = {
        "from_attributes": True
    }