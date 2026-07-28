SELECT 
    e.nome AS especialidade,
    c.queixa_principal,
    COUNT(*) AS total
FROM consultas c
JOIN medicos m ON c.medico_id = m.id
JOIN especialidades e ON m.especialidade_id = e.id
WHERE e.nome IN ('Dermatologia', 'Endocrinologia', 'Ginecologia', 'Ortopedia', 'Pediatria')
GROUP BY e.id, c.queixa_principal
ORDER BY e.nome, total DESC

--selecionando as especialidades, queixas principais e o total de consultas para cada combinação, filtrando apenas as especialidades especificadas e ordenando pelo nome da especialidade e pelo total de consultas em ordem decrescente.