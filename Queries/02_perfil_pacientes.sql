SELECT 
    sexo,
    COUNT(*) AS total
FROM pacientes
WHERE sexo IN ('M', 'F')
GROUP BY sexo

--selecione a quantidade de pacientes por sexo, considerando apenas os registros onde o sexo é masculino ('M') ou feminino ('F'). O resultado será agrupado pelo campo 'sexo' e exibirá o total de pacientes para cada grupo.
