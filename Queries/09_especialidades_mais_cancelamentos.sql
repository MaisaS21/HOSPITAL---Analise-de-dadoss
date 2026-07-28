SELECT 
    e.nome AS especialidade,
    COUNT(c.id) AS total_cancelados
FROM consultas c
JOIN medicos m ON c.medico_id = m.id
JOIN especialidades e ON m.especialidade_id = e.id
WHERE c.status = 'CANCELADA'
GROUP BY e.id
ORDER BY total_cancelados DESC
LIMIT 5

--selecionando as 5 especialidades com o maior número de consultas canceladas.
