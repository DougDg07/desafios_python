# Preparação de nomes para backup

Exercício de Python que padroniza uma lista de nomes de arquivos.

## Objetivo

Preparar nomes para uma futura rotina de backup,
removendo espaços extras e padronizando letras.

O programa trabalha apenas com textos.
Ele não renomeia arquivos nem realiza backups.

## Regras

- Remover espaços do início e do fim dos nomes.
- Converter letras para minúsculas.
- Ignorar nomes vazios após a limpeza.
- Preservar espaços internos, ordem e repetições.
- Manter a lista original intacta.
- Exibir a nova lista e seu total de elementos.

## Conceitos praticados

- Listas e repetição com for
- Condições com if
- Manipulação de texto com strip() e lower()
- Adição de elementos com append()
- Contagem de elementos com len()

## Como executar

Com o Python instalado, abra o terminal na pasta do exercício:

```bash
python preparar_backup.py
```

Não é necessário instalar bibliotecas externas.

## Resultado esperado

```text
Arquivos preparados: ['relatorio.pdf', 'clientes.csv', 'foto.png', 'backup.zip']
Total: 4
```

## Casos de teste

| Entrada | Lista esperada | Total |
|---|---|---|
| Lista original | ['relatorio.pdf', 'clientes.csv', 'foto.png', 'backup.zip'] | 4 |
| [" A.TXT ", "", "   "] | ['a.txt'] | 1 |
| [" Meu Relatorio.PDF "] | ['meu relatorio.pdf'] | 1 |
| ["A.TXT", "a.txt"] | ['a.txt', 'a.txt'] | 2 |
| [] | [] | 0 |

## Sobre o desenvolvimento

Solução desenvolvida por mim como exercício de estudo para futuros projetos.
