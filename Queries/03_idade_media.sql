SELECT 
    AVG(CAST((strftime('%Y', 'now') - strftime('%Y', data_nasc)) AS INTEGER)) AS idade_media
FROM pacientes

--seleciona a idade média dos pacientes, calculando a diferença entre o ano atual e o ano de nascimento (data_nasc) de cada paciente, convertendo para inteiro e depois calculando a média.