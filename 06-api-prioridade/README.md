# API de classificação de prioridade

API desenvolvida em Python com Flask que classifica a
prioridade de um chamado conforme os dias de espera.

## Regras

- De 0 a 2 dias: prioridade normal.
- A partir de 3 dias: prioridade alta.

A resposta contém os campos "dias" e "prioridade".

## Tecnologias e conceitos praticados

- Python e Flask
- Rotas HTTP com método GET
- Parâmetros na URL
- Funções e condições
- Respostas em JSON

## Como executar

Com o Python instalado, abra o terminal na pasta deste projeto.

Instale a dependência:

```bash
python -m pip install -r requirements.txt
```

Inicie o servidor local:

```bash
python -m flask --app app run
```

No navegador do mesmo computador, acesse:

http://127.0.0.1:5000/prioridade/3

Para encerrar o servidor, pressione Ctrl + C no terminal.

## Exemplo de resposta

```json
{
    "dias": 3,
    "prioridade": "alta"
}
```

## Casos de teste

| Caminho | Dias | Prioridade esperada |
|---|---:|---|
| /prioridade/0 | 0 | normal |
| /prioridade/2 | 2 | normal |
| /prioridade/3 | 3 | alta |
| /prioridade/10 | 10 | alta |

