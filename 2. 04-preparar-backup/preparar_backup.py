arquivos = [
    " Relatorio.PDF ",
    "CLIENTES.CSV",
    "   ",
    "Foto.PNG",
    " backup.ZIP",
]

preparados = []

for nome in arquivos:
    limpo = nome.strip().lower()
    if limpo != "":
        preparados.append(limpo)

print(f"Arquivos preparados: {preparados}")
print(f"Total: {len(preparados)}")
