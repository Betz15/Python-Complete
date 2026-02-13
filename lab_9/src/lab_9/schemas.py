# schemas.py - Modelos Pydantic simples
from typing import Optional

from pydantic import BaseModel


# Para crear pedidos
class OrderCreate(BaseModel):
    description: Optional[str] = "Pedido del laboratorio"


# Para responder
class OrderResponse(BaseModel):
    id: int
    customer_name: str
    description: str
    status: str
