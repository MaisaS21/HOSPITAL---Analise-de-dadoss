SELECT 
    e.nome AS especialidade,
    SUM(CASE WHEN c.status = 'REALIZADA' THEN 1 ELSE 0 END) AS total_realizadas,
    SUM(CASE WHEN c.status = 'CANCELADA' THEN 1 ELSE 0 END) AS total_canceladas,
    ROUND(
        (SUM(CASE WHEN c.status = 'CANCELADA' THEN 1 ELSE 0 END) * 100.0) / 
        COUNT(*), 2
    ) AS taxa_cancelamento
FROM consultas c
JOIN medicos m ON c.medico_id = m.id
JOIN especialidades e ON m.especialidade_id = e.id
GROUP BY e.id
ORDER BY taxa_cancelamento DESC

--selecione as especialidades com maior taxa de cancelamento, mostrando o total de consultas realizadas, total de consultas canceladas e a taxa de cancelamento em porcentagem.
 