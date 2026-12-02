# Árvores B e Indexação em Bancos de Dados

## Trabalho de Estruturas de Dados II

- **Instituição:** Unipê — Centro Universitário de João Pessoa
- **Professor:** Edkallenn Silva de Lima
- **Integrantes:** Paulo Marcelo e 

- **Tema:** Árvores B, árvores B+ e indexação em bancos de dados

## 1. Objetivo

Este projeto apresenta uma implementação de uma Árvore B em Python,
relacionando os conceitos de Estrutura de Dados II com a organização
e a recuperação eficiente de informações.

A implementação demonstra inserção, busca, divisão de nós e percurso ordenado.

## 2. Conceitos abordados

- Nós com múltiplas chaves e múltiplos filhos.
- Chaves ordenadas.
- Balanceamento da Árvore B.
- Inserção e divisão de nós (*split*).
- Busca de elementos.
- Percurso em ordem.
- Indexação em bancos de dados.

## 3. Arquivos

- `arvore_b.py`: implementação da Árvore B.
- `testes.py`: testes automatizados.
- `exemplo_postgresql.sql`: exemplo complementar de índice B-tree no PostgreSQL.

## 4. Requisitos

- Python 3 instalado.
- PostgreSQL e pgAdmin são opcionais, necessários apenas para executar o exemplo SQL.

Não são necessárias bibliotecas externas para executar a implementação Python.

## 5. Como executar

No terminal, dentro da pasta do projeto:

```bash
python arvore_b.py
```

Para executar os testes:

```bash
python -m unittest -v testes.py
```

No Windows, também é possível utilizar `py` no lugar de `python`.

## 6. Funcionamento da implementação

A árvore utiliza grau mínimo 2. Cada nó pode armazenar de 1 a 3 chaves
e possuir até 4 filhos.

Quando um nó atinge sua capacidade máxima, ocorre uma divisão (*split*):
a chave mediana é promovida ao nó pai, mantendo a estrutura organizada.

A busca utiliza a ordenação das chaves para escolher o filho adequado.
O percurso em ordem apresenta todos os valores em ordem crescente.

## 7. Complexidade

Para uma Árvore B balanceada, considerando grau mínimo fixo:

- Busca: O(log n).
- Inserção: O(log n).
- Percurso completo: O(n).

O percurso completo visita todos os elementos armazenados.

## 8. Relação com bancos de dados

Índices organizam chaves e referências para facilitar a localização de registros.
O arquivo `exemplo_postgresql.sql` demonstra a criação de um índice B-tree
no PostgreSQL e o uso de `EXPLAIN ANALYZE` para observar o plano de execução.

## 9. Vídeo
(https://www.youtube.com/watch?v=pMO3oPD4gcY)

## 10. Referência

Documentação oficial do PostgreSQL:
https://www.postgresql.org/docs/current/indexes.html
