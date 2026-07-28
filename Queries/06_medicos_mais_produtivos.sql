SELECT
    m.nome AS medico,
    e.nome AS especialidade,
    COUNT(c.id) AS total_consultas
FROM consultas c
JOIN medicos m ON c.medico_id = m.id
JOIN especialidades e ON m.especialidade_id = e.id
WHERE c.status = 'REALIZADA'
GROUP BY m.id
ORDER BY total_consultas DESC
LIMIT 5 

--selecione as 5 especialidades com o maior número de consultas realizadas, juntamente com o nome do médico responsável por cada especialidade.