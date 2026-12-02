-- EXEMPLO DE INDEXAÇÃO NO POSTGRESQL
-- Este arquivo é complementar à implementação da Árvore B em Python.
-- O PostgreSQL utiliza índices B-tree; não confundir com a classe
-- Árvore B implementada em arvore_b.py.

CREATE TABLE IF NOT EXISTS clientes (
    id SERIAL PRIMARY KEY,
    nome VARCHAR(100),
    cpf VARCHAR(11) NOT NULL
);

INSERT INTO clientes (nome, cpf)
VALUES
    ('Joao', '12345678900'),
    ('Maria', '98765432100'),
    ('Pedro', '45678912300'),
    ('Ana', '32165498700');

-- Consulta inicial: observe o plano escolhido pelo PostgreSQL.
EXPLAIN ANALYZE
SELECT *
FROM clientes
WHERE cpf = '98765432100';

-- Criação de índice B-tree na coluna CPF.
CREATE INDEX idx_clientes_cpf
ON clientes USING BTREE (cpf);

ANALYZE clientes;

-- Execute novamente e observe o plano.
EXPLAIN ANALYZE
SELECT *
FROM clientes
WHERE cpf = '98765432100';

-- Em tabelas pequenas, o PostgreSQL pode preferir Sequential Scan,
-- mesmo quando existe um índice. O otimizador escolhe o plano
-- estimado como mais eficiente.
