from fastapi import APIRouter
import crud
from schemas import ItemCompra

router = APIRouter()

@router.get("/compras")
def listar_compras():
    lista=crud.ler_dados()
    return lista

@router.post("/adicionar_item")
def adicionar_compra(item:ItemCompra):
    item_salvo = crud.adicionar_item_lista(item.id,item.nome,item.quantidade,item.valor_estimado,item.comprado)
    return item_salvo