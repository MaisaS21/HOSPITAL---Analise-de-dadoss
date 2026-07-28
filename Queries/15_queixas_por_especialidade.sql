SELECT 
    e.nome AS especialidade,
    c.queixa_principal,
    COUNT(*) AS total
FROM consultas c
JOIN medicos m ON c.medico_id = m.id
JOIN especialidades e ON m.especialidade_id = e.id
WHERE c.status = 'REALIZADA'
GROUP BY e.id, c.queixa_principal
ORDER BY e.nome, total DESC

--seleciona a especialidade, a queixa principal e o total de consultas realizadas para cada combinação de especialidade e queixa principal, ordenando pelo nome da especialidade e pelo total em ordem decrescen