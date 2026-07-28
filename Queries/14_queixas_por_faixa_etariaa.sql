SELECT 
    CASE 
        WHEN (strftime('%Y', 'now') - strftime('%Y', p.data_nasc)) < 18 THEN 'Menor de 18'
        WHEN (strftime('%Y', 'now') - strftime('%Y', p.data_nasc)) BETWEEN 18 AND 40 THEN '18-40'
        WHEN (strftime('%Y', 'now') - strftime('%Y', p.data_nasc)) BETWEEN 41 AND 60 THEN '41-60'
        ELSE '60+'
    END AS faixa_etaria,
    c.queixa_principal,
    COUNT(*) AS total
FROM consultas c
JOIN pacientes p ON c.paciente_id = p.id
GROUP BY faixa_etaria, c.queixa_principal
ORDER BY faixa_etaria, total DESC

--selecionando a quantidade de consultas por faixa etária e queixa principal, ordenando do maior para o menor número de consultas, destacando a faixa etária e a quatidade de cada queixa.