from flask import Flask

app = Flask(__name__)

@app.get("/prioridade/<int:dias>")
def consultar_prioridade(dias):
    if dias >= 3:
        prioridade = "alta"
    else:
        prioridade = "normal"

    return {"dias": dias, "prioridade": prioridade}
