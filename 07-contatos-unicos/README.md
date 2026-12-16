# Contatos únicos

Exercício de Python que prepara uma lista de e-mails,
removendo contatos duplicados e entradas vazias.

## Objetivo

Retornar uma nova lista com contatos únicos,
preservando a ordem da primeira ocorrência.

## Regras

- Ignorar textos vazios.
- Remover e-mails repetidos.
- Manter a ordem original.
- Preservar a lista recebida.
- Retornar uma lista vazia quando não houver contatos válidos.

O exercício considera e-mails em minúsculas e sem
espaços extras. Não realiza validação de formato
nem envio de mensagens.

## Conceitos praticados

- Listas
- Funções e parâmetros
- Repetição com for
- Condições com if
- Operador lógico and
- Verificação de presença com not in
- Adição de elementos com append()
- Retorno com return

## Como executar

Com o Python instalado, abra o terminal na pasta do exercício:

```bash
python contatos.py
```

Não é necessário instalar bibliotecas externas.

## Resultado esperado

```text
['ana@exemplo.com', 'bruno@exemplo.com', 'carla@exemplo.com']
```

## Casos de teste

| Entrada | Resultado esperado |
|---|---|
| Lista original | Ana, Bruno e Carla, nessa ordem |
| Dois e-mails iguais | Apenas uma ocorrência |
| B, A, B | B, A |
| Apenas textos vazios | [] |
| Lista vazia | [] |
