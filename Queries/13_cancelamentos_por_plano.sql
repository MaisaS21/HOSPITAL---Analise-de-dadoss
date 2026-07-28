SELECT 
    p.plano_saude,
    COUNT(c.id) AS total_cancelamentos
FROM consultas c
JOIN pacientes p ON c.paciente_id = p.id
WHERE c.status = 'CANCELADA'
GROUP BY p.plano_saude
ORDER BY total_cancelamentos DESC

--selecionando o plano de saúde e a quantidade de cancelamentos de consultas por plano de saúde, ordenando do maior para o menor número de cancelamentos.