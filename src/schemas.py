from enum import Enum
from pydantic import BaseModel, Field


class OrderCategory(str, Enum):
    ORDER = "order"
    PRICE_INQUIRY = "price_inquiry"
    COMPLAINT = "complaint"
    OUT_OF_SCOPE = "out_of_scope"


class OrderItem(BaseModel):
    product_name: str
    quantity: float = Field(gt=0)
    unit: str


class OrderInput(BaseModel):
    raw_message: str = Field(min_length=5)
    client_code: str = Field(pattern=r"^CLI-\d{4}$")


class OrderOutput(BaseModel):
    category: OrderCategory
    items: list[OrderItem] = Field(default_factory=list)
    requires_human_review: bool
    confidence: float = Field(ge=0, le=1)
