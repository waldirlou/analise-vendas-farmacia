-- Receita e ticket médio por mês
SELECT strftime('%Y-%m', data) AS mes,
       COUNT(*) AS vendas,
       ROUND(SUM(valor_liquido), 2) AS receita_liquida,
       ROUND(AVG(valor_liquido), 2) AS ticket_medio
FROM vendas
GROUP BY mes
ORDER BY mes;

-- Top 10 produtos por receita
SELECT produto,
       categoria,
       SUM(quantidade) AS unidades,
       ROUND(SUM(valor_liquido), 2) AS receita_liquida
FROM vendas
GROUP BY produto, categoria
ORDER BY receita_liquida DESC
LIMIT 10;

-- Desempenho por loja e canal
SELECT loja,
       canal,
       COUNT(*) AS vendas,
       ROUND(SUM(valor_liquido), 2) AS receita_liquida,
       ROUND(AVG(valor_liquido), 2) AS ticket_medio
FROM vendas
GROUP BY loja, canal
ORDER BY receita_liquida DESC;

-- Impacto do desconto na margem realizada
SELECT desconto_pct,
       COUNT(*) AS vendas,
       ROUND(SUM(valor_liquido), 2) AS receita_liquida,
       ROUND(100.0 * SUM(lucro_bruto) / SUM(valor_liquido), 2) AS margem_pct
FROM vendas
GROUP BY desconto_pct
ORDER BY desconto_pct;

-- Formas de pagamento mais usadas
SELECT forma_pagamento,
       COUNT(*) AS vendas,
       ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM vendas), 2) AS participacao_pct,
       ROUND(SUM(valor_liquido), 2) AS receita_liquida
FROM vendas
GROUP BY forma_pagamento
ORDER BY vendas DESC;
