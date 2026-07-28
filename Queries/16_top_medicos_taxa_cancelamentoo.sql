SELECT 
    medico,
    especialidade,
    consultas_realizadas,
    cancelamentos,
    taxa_cancelamento
FROM (
    SELECT 
        m.nome AS medico,
        e.nome AS especialidade,
        COUNT(CASE WHEN c.status = 'REALIZADA' THEN 1 END) AS consultas_realizadas,
        COUNT(CASE WHEN c.status = 'CANCELADA' THEN 1 END) AS cancelamentos,
        ROUND(
            (COUNT(CASE WHEN c.status = 'CANCELADA' THEN 1 END) * 100.0) / 
            COUNT(CASE WHEN c.status = 'REALIZADA' THEN 1 END), 
            2
        ) AS taxa_cancelamento
    FROM medicos m
    JOIN especialidades e ON m.especialidade_id = e.id
    LEFT JOIN consultas c ON m.id = c.medico_id
    GROUP BY m.id
    HAVING consultas_realizadas > 0
)
ORDER BY taxa_cancelamento 
LIMIT 10

--selecione os 10 médicos com a maior taxa de cancelamento de consultas, mostrando o nome do médico, especialidade, número de consultas realizadas, número de cancelamentos e a taxa de cancelamento em porcentagem.