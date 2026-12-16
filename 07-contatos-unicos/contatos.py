emails = [
    "ana@exemplo.com",
    "bruno@exemplo.com",
    "ana@exemplo.com",
    "",
    "carla@exemplo.com",
    "bruno@exemplo.com",
]

def preparar_contatos(emails):
    unicos = []

    for email in emails:
        if email != "" and email not in unicos:
            unicos.append(email)

    return unicos

print(preparar_contatos(emails))
