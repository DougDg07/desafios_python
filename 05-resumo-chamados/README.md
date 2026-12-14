# Resumo de chamados por status

Exercício de Python que conta chamados de suporte
e apresenta a quantidade de cada status.

## Objetivo

Criar uma função que recebe uma lista de chamados
e retorna um dicionário com as contagens.

## Regras

- Contar chamados abertos, em andamento e concluídos.
- Manter os três status no resultado, mesmo com contagem zero.
- Retornar todas as contagens zeradas para uma lista vazia.
- Preservar a lista original.

O exercício considera que todos os chamados possuem
um dos três status válidos.

## Conceitos praticados

- Listas e dicionários
- Funções e parâmetros
- Repetição com for
- Contadores em valores de um dicionário
- Acesso a chaves usando dados de outro dicionário
- Retorno com return

## Como executar

Com o Python instalado, abra o terminal na pasta do exercício:

```bash
python resumo_chamados.py
```

Não é necessário instalar bibliotecas externas.

## Resultado esperado

```python
{
    "aberto": 3,
    "em andamento": 1,
    "concluido": 2
}
```

## Casos de teste

| Entrada | Aberto | Em andamento | Concluído |
|---|---:|---:|---:|
| Lista original | 3 | 1 | 2 |
| Um chamado aberto | 1 | 0 | 0 |
| Dois chamados concluídos | 0 | 0 | 2 |
| Lista vazia | 0 | 0 | 0 |
