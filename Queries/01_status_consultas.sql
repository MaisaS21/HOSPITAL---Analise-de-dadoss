SELECT
    status,
    COUNT(*)  AS total
FROM consultas
GROUP BY status
ORDER BY total DESC

--selecione as colunas status e total da tabela consultas, contando o número de ocorrências de cada status, agrupando os resultados pelo status e ordenando pelo total em ordem decrescente.