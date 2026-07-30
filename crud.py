import os
import json

arquivo = "dados.json"

def ler_dados():
    with open(arquivo, "r", encoding="utf-8") as lista:
        return json.load(lista)
    
def adicionar_item_lista(id,nome,quantidade,valor_estimado,comprado):
    lista_atual = ler_dados()
    novo_item = {
        "id":id,
        "nome":nome,
        "quantidade": quantidade,
        "valor_estimado": valor_estimado,
        "comprado":comprado
    }
    lista_atual.append(novo_item)
    with open(arquivo, "w", encoding="utf-8") as lista:
        json.dump(lista_atual, lista, indent=4)
        return novo_item