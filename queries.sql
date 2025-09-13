-- queries.sql
-- ------------------------------
-- 1. Listar todos os clientes
SELECT * 
FROM clientes;

-- ------------------------------
-- 2. Listar produtos de uma categoria específica
SELECT nome, preco 
FROM produtos 
WHERE categoria = 'Maquiagem';

-- ------------------------------
-- 3. Listar pedidos de um cliente específico
SELECT p.id_pedido, p.data_pedido, p.valor_total
FROM pedidos p
JOIN clientes c ON p.id_cliente = c.id_cliente
WHERE c.nome = 'Bianca Soares';

-- ------------------------------
-- 4. Listar itens de um pedido específico
SELECT i.id_item, pr.nome AS produto, i.quantidade, i.preco_unitario
FROM itens_pedido i
JOIN produtos pr ON i.id_produto = pr.id_produto
WHERE i.id_pedido = 1;

-- ------------------------------
-- 5. Total gasto por cada cliente
SELECT c.nome, SUM(p.valor_total) AS total_gasto
FROM clientes c
JOIN pedidos p ON c.id_cliente = p.id_cliente
GROUP BY c.nome;

-- ------------------------------
-- 6. Produtos mais vendidos
SELECT pr.nome, SUM(i.quantidade) AS total_vendido
FROM produtos pr
JOIN itens_pedido i ON pr.id_produto = i.id_produto
GROUP BY pr.nome
ORDER BY total_vendido DESC;

-- ------------------------------
-- 7. Pedidos com valor acima de R$100
SELECT * 
FROM pedidos
WHERE valor_total > 100;

-- ------------------------------
-- 8. Total de clientes por cidade
SELECT cidade, COUNT(*) AS total_clientes
FROM clientes
GROUP BY cidade;

-- ------------------------------
-- 9. Valor médio dos pedidos
SELECT AVG(valor_total) AS media_pedidos
FROM pedidos;

-- ------------------------------
-- 10. Produtos que não foram vendidos
SELECT nome
FROM produtos
WHERE id_produto NOT IN (
    SELECT id_produto FROM itens_pedido
);
