chamados = [
    {"id": 1, "status": "aberto"},
    {"id": 2, "status": "concluido"},
    {"id": 3, "status": "aberto"},
    {"id": 4, "status": "em andamento"},
    {"id": 5, "status": "concluido"},
    {"id": 6, "status": "aberto"},
]

def resumir_chamados(chamados):
    resumo = {"aberto": 0, "em andamento": 0, "concluido": 0}

    for chamado in chamados:
        resumo[chamado["status"]] += 1

    return resumo

print(resumir_chamados(chamados))
