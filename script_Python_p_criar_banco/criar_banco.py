import sqlite3
import random
from datetime import datetime, timedelta

conn = sqlite3.connect('Hospital.db')
cursor = conn.cursor()

# DROP TABLES
cursor.execute('DROP TABLE IF EXISTS pacientes')
cursor.execute('DROP TABLE IF EXISTS medicos')
cursor.execute('DROP TABLE IF EXISTS consultas')
cursor.execute('DROP TABLE IF EXISTS receitas')
cursor.execute('DROP TABLE IF EXISTS especialidades')
cursor.execute('DROP TABLE IF EXISTS exames')
cursor.execute('DROP TABLE IF EXISTS internacoes')
cursor.execute('DROP TABLE IF EXISTS funcionarios')

print("=" * 60)
print(" CRIANDO BANCO DE DADOS HOSPITALAR ")
print("=" * 60)

# 1. ESPECIALIDADES
cursor.execute('''
    CREATE TABLE especialidades(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT,
        descricao TEXT
    )
''')

especialidades = [
    ('Cardiologia', 'Doenças do coração'),
    ('Ortopedia', 'Sistema musculoesquelético'),
    ('Pediatria', 'Saúde infantil'),
    ('Dermatologia', 'Pele e anexos'),
    ('Ginecologia', 'Saúde da mulher'),
    ('Neurologia', 'Sistema nervoso'),
    ('Oftalmologia', 'Olhos e visão'),
    ('Psiquiatria', 'Saúde mental'),
    ('Endocrinologia', 'Hormônios e metabolismo'),
    ('Oncologia', 'Tratamento de câncer'),
    ('Urologia', 'Sistema urinário'),
    ('Anestesiologia', 'Anestesia e dor')
]
cursor.executemany('INSERT INTO especialidades (nome, descricao) VALUES (?, ?)', especialidades)
print("✅ Especialidades criadas")

# 2. MEDICOS (COM IDs ÚNICOS)
cursor.execute('''
    CREATE TABLE medicos(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT,
        especialidade_id INTEGER,
        crm TEXT,
        data_admissao TEXT,
        salario REAL,
        telefone TEXT,
        FOREIGN KEY (especialidade_id) REFERENCES especialidades(id)
    )
''')

nomes_medicos = [
    "Dr. Carlos Alberto", "Dra. Mariana Santos", "Dr. Roberto Silva", "Dra. Fernanda Lima",
    "Dr. Paulo Souza", "Dra. Ana Beatriz", "Dr. Ricardo Oliveira", "Dra. Juliana Costa",
    "Dr. Marcos Pereira", "Dra. Patricia Rocha", "Dr. Antonio Nunes", "Dra. Beatriz Lopes",
    "Dr. Eduardo Gomes", "Dra. Camila Martins", "Dr. Thiago Rodrigues", "Dra. Isabela Freitas",
    "Dr. Daniel Castro", "Dra. Renata Duarte", "Dr. Leandro Monteiro", "Dra. Simone Borges"
]


medicos = []
for i in range(1, 501):  # ID começa em 1 e vai até 500
    nome = random.choice(nomes_medicos) + f" {random.randint(1, 100)}"
    especialidade_id = random.randint(1, 12)
    crm = f"CRM-{random.randint(10000, 99999)}/{random.choice(['SP','RJ','MG','RS','PR','BA','PE','CE','DF','GO'])}"
    data_admissao = datetime(2000, 1, 1) + timedelta(days=random.randint(0, 8000))
    data_admissao = data_admissao.strftime('%Y-%m-%d')
    salario = round(random.uniform(8000, 25000), 2)
    telefone = f"({random.randint(11,99)}) 9{random.randint(1000, 9999)}-{random.randint(1000, 9999)}"
    medicos.append((i, nome, especialidade_id, crm, data_admissao, salario, telefone))  

cursor.executemany('INSERT INTO medicos (id, nome, especialidade_id, crm, data_admissao, salario, telefone) VALUES (?, ?, ?, ?, ?, ?, ?)', medicos)
print(f"✅ {len(medicos)} médicos criados com IDs únicos")

# 3. PACIENTES (20.000)
cursor.execute('''
    CREATE TABLE pacientes(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT,
        data_nasc TEXT,
        sexo TEXT,
        telefone TEXT,
        email TEXT,
        cidade TEXT,
        uf TEXT,
        plano_saude TEXT
    )
''')

nomes_pacientes = [
    "José", "Maria", "Pedro", "Ana", "Lucas", "Juliana", "Carlos", "Patrícia",
    "Roberto", "Fernanda", "Ricardo", "Camila", "André", "Tatiane", "Felipe",
    "Larissa", "Bruno", "Amanda", "Diego", "Priscila", "Gustavo", "Vanessa",
    "Gabriel", "Letícia", "Thiago", "Beatriz", "Rafael", "Carolina", "Daniel", "Isabela"
]
sobrenomes = ["Silva", "Santos", "Oliveira", "Costa", "Pereira", "Rocha", "Almeida", "Lima", "Nunes", "Souza",
              "Mendes", "Martins", "Carvalho", "Barros", "Dias", "Gonçalves", "Teixeira", "Freitas", "Araújo", "Nogueira"]
planos = ["Unimed", "Bradesco Saúde", "SulAmérica", "Amil", "NotreDame", "Hapvida", "Porto Seguro", "Sempre Saúde"]
cidades = ["São Paulo", "Rio de Janeiro", "Belo Horizonte", "Curitiba", "Porto Alegre", "Salvador", "Fortaleza", "Recife", "Brasília", "Goiânia"]
ufs = ["SP", "RJ", "MG", "PR", "RS", "BA", "CE", "PE", "DF", "GO"]

pacientes = []
for i in range(20000):
    nome = f"{random.choice(nomes_pacientes)} {random.choice(sobrenomes)}"
    data_nasc = datetime(1940, 1, 1) + timedelta(days=random.randint(0, 30000))
    data_nasc = data_nasc.strftime('%Y-%m-%d')
    sexo = random.choice(["M", "F"])
    telefone = f"({random.randint(11,99)}) 9{random.randint(1000, 9999)}-{random.randint(1000, 9999)}"
    email = f"{nome.lower().replace(' ', '.')}{random.randint(1, 100)}@email.com"
    cidade = random.choice(cidades)
    uf = random.choice(ufs)
    plano = random.choice(planos)
    pacientes.append((nome, data_nasc, sexo, telefone, email, cidade, uf, plano))

cursor.executemany('INSERT INTO pacientes (nome, data_nasc, sexo, telefone, email, cidade, uf, plano_saude) VALUES (?, ?, ?, ?, ?, ?, ?, ?)', pacientes)
print(f"✅ {len(pacientes)} pacientes criados")

# 4. CONSULTAS (10.000)
cursor.execute('''
    CREATE TABLE consultas(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        paciente_id INTEGER,
        medico_id INTEGER,
        data_consulta TEXT,
        horario TEXT,
        status TEXT,
        tipo_consulta TEXT,
        queixa_principal TEXT,
        FOREIGN KEY (paciente_id) REFERENCES pacientes(id),
        FOREIGN KEY (medico_id) REFERENCES medicos(id)
    )
''')

cursor.execute("SELECT id FROM pacientes")
paciente_ids = [row[0] for row in cursor.fetchall()]
cursor.execute("SELECT id FROM medicos")
medico_ids = [row[0] for row in cursor.fetchall()]

statuses = ["REALIZADA", "PENDENTE", "CANCELADA", "AGENDADA"]
tipos = ["Consulta", "Retorno", "Emergência", "Check-up"]
queixas = [
    "Dor de cabeça", "Febre alta", "Dor abdominal", "Pressão alta", "Tosse persistente",
    "Fadiga extrema", "Dor nas costas", "Enjôo", "Insônia", "Ansiedade",
    "Dificuldade respiratória", "Palpitações", "Manchas na pele", "Queda de cabelo", "Dificuldade de memória"
]

consultas = []
for i in range(10000):
    paciente_id = random.choice(paciente_ids) 
    medico_id = random.choice(medico_ids)     
    data_consulta = datetime(2024, 1, 1) + timedelta(days=random.randint(0, 730))
    data_consulta = data_consulta.strftime('%Y-%m-%d')
    horario = f"{random.randint(8, 18)}:{random.choice(['00', '15', '30', '45'])}"
    status = random.choice(statuses)
    tipo_consulta = random.choice(tipos)
    queixa = random.choice(queixas)
    consultas.append((paciente_id, medico_id, data_consulta, horario, status, tipo_consulta, queixa))

cursor.executemany('INSERT INTO consultas (paciente_id, medico_id, data_consulta, horario, status, tipo_consulta, queixa_principal) VALUES (?, ?, ?, ?, ?, ?, ?)', consultas)
print(f"✅ {len(consultas)} consultas criadas")

# 5. RECEITAS (5.000)
cursor.execute('''
    CREATE TABLE receitas(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        consulta_id INTEGER,
        medicamento TEXT,
        dosagem TEXT,
        instrucoes TEXT,
        data_prescricao TEXT,
        FOREIGN KEY (consulta_id) REFERENCES consultas(id)
    )
''')


cursor.execute("SELECT id FROM consultas")
consulta_ids = [row[0] for row in cursor.fetchall()]

medicamentos = [
    ("Losartana", "50mg", "Tomar 1 comprimido ao dia pela manhã"),
    ("Omeprazol", "20mg", "Tomar 1 comprimido em jejum"),
    ("Amoxicilina", "500mg", "Tomar 1 comprimido de 8 em 8 horas"),
    ("Ibuprofeno", "600mg", "Tomar 1 comprimido de 6 em 6 horas"),
    ("Paracetamol", "750mg", "Tomar 1 comprimido de 6 em 6 horas"),
    ("Metformina", "850mg", "Tomar 1 comprimido 2x ao dia"),
    ("Enalapril", "10mg", "Tomar 1 comprimido ao dia"),
    ("Azitromicina", "500mg", "Tomar 1 comprimido ao dia por 3 dias"),
    ("Diclofenaco", "50mg", "Tomar 1 comprimido 3x ao dia"),
    ("Furosemida", "40mg", "Tomar 1 comprimido ao dia pela manhã"),
    ("Sinvastatina", "40mg", "Tomar 1 comprimido ao dia à noite"),
    ("Clonazepam", "2mg", "Tomar 1 gota sublingual ao deitar"),
    ("Prednisona", "20mg", "Tomar 1 comprimido ao dia pela manhã"),
    ("Dipirona", "500mg", "Tomar 1 comprimido em caso de dor"),
    ("Ciprofloxacino", "500mg", "Tomar 1 comprimido de 12 em 12 horas")
]

receitas = []
for i in range(5000):
    consulta_id = random.choice(consulta_ids)  
    med = random.choice(medicamentos)
    data_prescricao = datetime(2024, 1, 1) + timedelta(days=random.randint(0, 730))
    data_prescricao = data_prescricao.strftime('%Y-%m-%d')
    receitas.append((consulta_id, med[0], med[1], med[2], data_prescricao))

cursor.executemany('INSERT INTO receitas (consulta_id, medicamento, dosagem, instrucoes, data_prescricao) VALUES (?, ?, ?, ?, ?)', receitas)
print(f"✅ {len(receitas)} receitas criadas")

# 6. EXAMES (3.000)
cursor.execute('''
    CREATE TABLE exames(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        consulta_id INTEGER,
        tipo TEXT,
        resultado TEXT,
        data_solicitacao TEXT,
        data_resultado TEXT,
        FOREIGN KEY (consulta_id) REFERENCES consultas(id)
    )
''')

tipos_exames = ["Hemograma", "Eletrocardiograma", "Raio-X", "Ultrassom", "Ressonância", "Glicemia", "Colesterol", "Urina"]
resultados = ["Normal", "Alterado", "Inconclusivo", "Urgente"]

exames = []
for i in range(3000):
    consulta_id = random.choice(consulta_ids)  
    tipo = random.choice(tipos_exames)
    resultado = random.choice(resultados)
    data_solicitacao = datetime(2024, 1, 1) + timedelta(days=random.randint(0, 700))
    data_solicitacao = data_solicitacao.strftime('%Y-%m-%d')
    data_resultado = datetime(2024, 1, 1) + timedelta(days=random.randint(0, 730))
    data_resultado = data_resultado.strftime('%Y-%m-%d')
    exames.append((consulta_id, tipo, resultado, data_solicitacao, data_resultado))

cursor.executemany('INSERT INTO exames (consulta_id, tipo, resultado, data_solicitacao, data_resultado) VALUES (?, ?, ?, ?, ?)', exames)
print(f"✅ {len(exames)} exames criados")

# 7. INTERNACOES (2.000)
cursor.execute('''
    CREATE TABLE internacoes(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        paciente_id INTEGER,
        data_entrada TEXT,
        data_saida TEXT,
        motivo TEXT,
        enfermaria TEXT,
        FOREIGN KEY (paciente_id) REFERENCES pacientes(id)
    )
''')

motivos = ["Cirurgia", "Pneumonia", "Fratura", "Infecção", "Parto", "Acidente", "Crise hipertensiva", "Diabetes"]
enfermarias = ["Enf. 101", "Enf. 102", "Enf. 103", "UTI 1", "UTI 2", "Enf. 201", "Enf. 202", "Enf. 203"]

internacoes = []
for i in range(2000):
    paciente_id = random.choice(paciente_ids)  
    data_entrada = datetime(2024, 1, 1) + timedelta(days=random.randint(0, 700))
    data_entrada = data_entrada.strftime('%Y-%m-%d')
    data_saida = datetime(2024, 1, 1) + timedelta(days=random.randint(0, 730))
    data_saida = data_saida.strftime('%Y-%m-%d')
    motivo = random.choice(motivos)
    enfermaria = random.choice(enfermarias)
    internacoes.append((paciente_id, data_entrada, data_saida, motivo, enfermaria))

cursor.executemany('INSERT INTO internacoes (paciente_id, data_entrada, data_saida, motivo, enfermaria) VALUES (?, ?, ?, ?, ?)', internacoes)
print(f"✅ {len(internacoes)} internações criadas")

# 8. FUNCIONARIOS (100)
cursor.execute('''
    CREATE TABLE funcionarios(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT,
        cargo TEXT,
        setor TEXT,
        data_admissao TEXT,
        salario REAL,
        telefone TEXT
    )
''')

cargos = ["Enfermeiro", "Técnico de Enfermagem", "Recepcionista", "Farmacêutico", "Radiologista", "Nutricionista", "Fisioterapeuta", "Psicólogo"]
setores = ["Enfermaria", "UTI", "Recepção", "Farmácia", "Imagem", "Nutrição", "Fisioterapia", "Psicologia"]

funcionarios = []
for i in range(100):
    nome = f"{random.choice(nomes_pacientes)} {random.choice(sobrenomes)}"
    cargo = random.choice(cargos)
    setor = random.choice(setores)
    data_admissao = datetime(2010, 1, 1) + timedelta(days=random.randint(0, 5000))
    data_admissao = data_admissao.strftime('%Y-%m-%d')
    salario = round(random.uniform(2000, 10000), 2)
    telefone = f"({random.randint(11,99)}) 9{random.randint(1000, 9999)}-{random.randint(1000, 9999)}"
    funcionarios.append((nome, cargo, setor, data_admissao, salario, telefone))

cursor.executemany('INSERT INTO funcionarios (nome, cargo, setor, data_admissao, salario, telefone) VALUES (?, ?, ?, ?, ?, ?)', funcionarios)
print(f"✅ {len(funcionarios)} funcionários criados")

conn.commit()

print("\n" + "=" * 60)
print("--> BANCO DE DADOS COMPLETO!")
print("=" * 60)
print(f"""
--------- RESUMO:
   - 12 Especialidades
   - 500 Médicos (IDs únicos)
   - 20.000 Pacientes (IDs únicos)
   - 10.000 Consultas (com FKs válidas)
   - 5.000 Receitas
   - 3.000 Exames
   - 2.000 Internações
   - 100 Funcionários

-------- TABELAS DISPONÍVEIS:
   1. pacientes
   2. medicos
   3. especialidades
   4. consultas
   5. receitas
   6. exames
   7. internacoes
   8. funcionarios
""")

cursor.close()
conn.close()