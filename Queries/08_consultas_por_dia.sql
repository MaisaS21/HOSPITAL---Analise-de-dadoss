SELECT
    CASE strftime('%w', data_consulta)
        WHEN '0' THEN 'Domingo'
        WHEN '1' THEN 'Segunda'
        WHEN '2' THEN 'Terça'
        WHEN '3' THEN 'Quarta'
        WHEN '4' THEN 'Quinta'
        WHEN '5' THEN 'Sexta'
        WHEN '6' THEN 'Sábado'
    END AS dias_da_semana,
    COUNT(*) AS total_consultas
FROM consultas
WHERE status = 'REALIZADA'
GROUP BY dias_da_semana
ORDER BY total_consultas DESC

--seleciona o dia da semana e a quantidade de consultas realizadas, agrupando por dia da semana e ordenando pelo total de consultas em ordem decrescente.