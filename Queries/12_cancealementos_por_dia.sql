SELECT 
    CASE strftime('%w', data_consulta)
        WHEN '0' THEN 'Domingo'
        WHEN '1' THEN 'Segunda'
        WHEN '2' THEN 'Terça'
        WHEN '3' THEN 'Quarta'
        WHEN '4' THEN 'Quinta'
        WHEN '5' THEN 'Sexta'
        WHEN '6' THEN 'Sábado'
    END AS dia_semana,
    COUNT(*) AS total_cancelamentos
FROM consultas
WHERE status = 'CANCELADA'
GROUP BY dia_semana
ORDER BY total_cancelamentos DESC

--seleciona o dia da semana e a quantidade de cancelamentos de consultas, agrupando por dia da semana e ordenando pelo total de cancelamentos em ordem decrescente