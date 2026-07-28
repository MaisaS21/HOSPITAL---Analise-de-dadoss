SELECT
    e.nome AS especialidade,
    COUNT(c.id) AS total_consultas
FROM consultas c
JOIN medicos m ON c.medico_id = m.id
JOIN especialidades e ON m.especialidade_id = e.id
WHERE c.status = 'REALIZADA'
GROUP BY e.id
ORDER BY total_consultas DESC
LIMIT 5

--seleciona as especialidades médicas com o maior número de consultas realizadas, mostrando o nome da especialidade e o total de consultas realizadas para cada uma. O resultado é ordenado em ordem decrescente pelo total de consultas e limitado às 5 especialidades com mais consultas.