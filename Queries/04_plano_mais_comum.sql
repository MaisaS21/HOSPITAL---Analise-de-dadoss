SELECT
    plano_saude,
    COUNT(*) AS total
FROM pacientes
GROUP BY plano_saude
ORDER BY total DESC
LIMIT 1

--seleciona o plano de saúde com o maior número de pacientes cadastrados