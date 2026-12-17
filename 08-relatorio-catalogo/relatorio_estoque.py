catalogo = {
    "P01": "Mouse",
    "P02": "Teclado",
    "P03": "Headset",
}

estoque = [
    {"codigo": "P02", "quantidade": 4},
    {"codigo": "P01", "quantidade": 10},
    {"codigo": "P99", "quantidade": 2},
]

def montar_relatorio(estoque, catalogo):
    relatorio = []

    for item in estoque:
        relatorio.append({
            "codigo": item["codigo"],
            "nome": catalogo.get(item["codigo"], "Produto desconhecido"),
            "quantidade": item["quantidade"],
        })

    return relatorio

print(montar_relatorio(estoque, catalogo))
