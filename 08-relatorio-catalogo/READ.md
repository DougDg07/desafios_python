# Relatório de estoque com catálogo

Exercício de Python que combina as quantidades em estoque
com os nomes dos produtos de um catálogo.

## Objetivo

Retornar uma nova lista contendo código, nome e quantidade
de cada produto do estoque.

## Regras

- Buscar o nome pelo código do produto.
- Usar "Produto desconhecido" quando o código não existir.
- Preservar a ordem dos registros do estoque.
- Manter a lista e o catálogo originais intactos.
- Retornar uma lista vazia quando o estoque estiver vazio.

## Conceitos praticados

- Listas e dicionários
- Funções e parâmetros
- Repetição com for
- Consulta com get() e valor padrão
- Criação de dicionários
- Adição de elementos com append()
- Retorno com return

## Como executar

Com o Python instalado, abra o terminal na pasta do exercício:

```bash
python relatorio_estoque.py
```

Não é necessário instalar bibliotecas externas.

## Resultado esperado

```python
[
    {"codigo": "P02", "nome": "Teclado", "quantidade": 4},
    {"codigo": "P01", "nome": "Mouse", "quantidade": 10},
    {"codigo": "P99", "nome": "Produto desconhecido", "quantidade": 2},
]
```

A impressão no terminal pode aparecer em uma única linha.

## Casos de teste

| Caso | Resultado esperado |
|---|---|
| Dados originais | Três registros conforme o exemplo |
| P03 com quantidade zero | Headset com quantidade 0 |
| Estoque vazio | Lista vazia |
| Catálogo vazio | Todos os nomes como Produto desconhecido |
