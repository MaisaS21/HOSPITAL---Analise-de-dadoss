SELECT 
    m.nome AS medico,
    e.nome AS especialidade,
    COUNT(c.id) AS total_cancelados
FROM medicos m
JOIN especialidades e ON m.especialidade_id = e.id
LEFT JOIN consultas c ON m.id = c.medico_id AND c.status = 'CANCELADA'
GROUP BY m.id
ORDER BY total_cancelados DESC
LIMIT 5

--selecionando os 5 médicos com o maior número de consultas canceladas, juntamente com suas especialidades.
