from pydantic import BaseModel

class ItemCompra(BaseModel):
    id: int
    nome: str
    quantidade: int
    valor_estimado: float
    comprado: bool = False


