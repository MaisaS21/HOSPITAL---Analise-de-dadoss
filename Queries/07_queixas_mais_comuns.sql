SELECT
    queixa_principal,
    COUNT(*) AS total_queixas
FROM consultas
WHERE queixa_principal IS NOT NULL
GROUP BY queixa_principal
ORDER BY total_queixas DESC
LIMIT 10

--selecione as 10 principais queixas dos pacientes, juntamente com o número total de ocorrências de cada queixa.