# 🏥  HOSPITAL - Análise de Dados

> Projeto de análise de dados hospitalares desenvolvido com **SQL**, **Python** e **Looker Studio**. O projeto consiste na criação de um banco de dados sintético com 10.000 consultas, 20.000 pacientes, 500 médicos e 12 especialidades.

> Criado para aplicar conhecimentos de SQL, Python e análise de dados em um cenário 'realista', desde a geração dos dados até a comunicação dos resultados.

<br>


![SQL](https://img.shields.io/badge/SQL-003B57?style=flat&logo=sqlite&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=FFD43B)
![VS Code](https://img.shields.io/badge/VS%20Code-007ACC?style=flat&logo=visual-studio-code&logoColor=white)
![SQLTools](https://img.shields.io/badge/SQLTools-CC0000?style=flat&logo=visual-studio-code&logoColor=white)
![Looker Studio](https://img.shields.io/badge/Looker%20Studio-FBBC04?style=flat&logo=google&logoColor=black)

---

<br>


## 🗄️ Estrutura do BANCO DE DADOS

O banco foi criado com **8 tabelas interligadas**

| Tabela | Colunas |
|--------|---------|
| `pacientes` | id, nome, data_nasc, sexo, telefone, email, cidade, uf, plano_saude |
| `medicos` | id, nome, especialidade_id, crm, data_admissao, salario, telefone |
| `consultas` | id, paciente_id, medico_id, data_consulta, horario, status, tipo_consulta, queixa_principal |
| `especialidades` | id, nome, descricao |
| `receitas` | id, consulta_id, medicamento, dosagem, instrucoes, data_prescricao |
| `exames` | id, consulta_id, tipo, resultado, data_solicitacao, data_resultado |
| `internacoes` | id, paciente_id, data_entrada, data_saida, motivo, enfermaria |
| `funcionarios` | id, nome, cargo, setor, data_admissao, salario, telefone |

<br>

*As principais ligações são:*

- `consultas` é a tabela central que conecta ***pacientes***, ***médicos***, ***receitas*** e ***exames***
- `pacientes` se relaciona com ***consultas*** e ***internações***
- `medicos` se relaciona com ***consultas*** e ***especialidades***

<br><br>

## 🔍 Análises realizadas <br>

|  | Análise | O que responde |
|----|---------|----------------|
| 1 | **Status das Consultas** | Distribuição das consultas por status (realizadas, canceladas, pendentes, agendadas) |
| 2 | **Especialidades mais procuradas** | Quais especialidades têm mais demanda |
| 3 | **Cancelamentos por dia da semana** | Em quais dias os pacientes desmarcam mais |
| 4 | **Queixas mais frequentes** | Quais são os principais motivos de atendimento |
| 5 | **Realizadas vs Canceladas** | Comparação por especialidade |
| 6 | **Cancelamentos por plano de saúde** | Há diferença entre os planos? |
| 7 | **Queixas por faixa etária** | Como as queixas variam com a idade |

<br><br>

## 📌 O que os dados mostraram

| Resultados | O que isso indica |
|------------|-------------------|
| **Taxa de cancelamento** (24,7%) | 1 em cada 4 consultas não acontece. Isso pode estar ligado a falhas no agendamento ou comunicação com o paciente. |
| **Especialidades mais procuradas** (Dermatologia (264) e Endocrinologia (242))| São as que têm maior demanda, mas também estão entre as que mais cancelam. A hipótese é que a alta procura gere filas de espera longas. |
| **Dias com mais cancelamentos** (Quarta (374) e Terça (371)) | Os cancelamentos são mais frequentes no meio da semana. Talvez a agenda nesses dias esteja sobrecarregada. |
| **Queixas por idade** (Jovens: fadiga; Idosos: palpitações) | As queixas variam conforme a faixa etária, o que mostra que o atendimento não pode ser padronizado. |
| **Cancelamentos por plano** (Variação de apenas 52 entre os planos) | O problema dos cancelamentos não está ligado a uma operadora específica, mas sim a fatores internos do hospital. |

<br><Br>

## 👩🏻‍💻 Tecnologias utilizadas
<br>

![Python](https://img.shields.io/badge/Python-003B57?logo=python&logoColor=FFD43B)   ➔  Para Geração dos dados sintéticos <br><br>
![SQLite](https://img.shields.io/badge/SQLite-003B57?logo=sqlite&logoColor=white)   ➔  Para Banco de dados <br><br>
![SQL](https://img.shields.io/badge/SQL-blue?)   ➔ Para Consultas e análises  <br><br>
![VS Code](https://img.shields.io/badge/VS%20Code-007ACC?logo=visual-studio-code&logoColor=white)
![SQLTools](https://img.shields.io/badge/SQLTools-CC0000?logo=visual-studio-code&logoColor=white)   ➔ Para Execução das queries <br><br> 
![Looker Studio](https://img.shields.io/badge/Looker%20Studio-FBBC04?style=flat&logo=google&logoColor=black)   ➔  Para Dashboard interativo <br><br>


<br><Br>

## 🗂️ Estrutura do projeto
│<br>
├── README.md <br>
├── requirements.txt <br>
│ <br>
├── script_Python_p_criar_banco/ <br>
│   └── criar_banco.py <br>
│ <br>
├── Banco_de_dados/ <br>
│   └── Hospital.db <br>
│ <br>
├── Queries/ <br>
│   ├── 01_status_consultas.sql <br>
│   ├── ... <br>
│   └── 17_consultas_queixas_faixa_etaria.sql <br>
│ <br>
├── Relatorio_da_analise/ <br>
│   └── RELATÓRIO - ANÁLISE HOSPITALAR.pdf <br>
│ <br>
├── print_queries/ <br>
│   ├── 01_status_consultas.jpeg <br>
│   ├── ... <br>
│   └── 17_top10_medicos_taxa_cancelamento.jpeg <br>
│ <br>
└── dashboard/ <br>
└── dashboard_hospitalar.pdf <br>

<br>

---

## 💡 O que eu aprendi e apliquei

| Tecnologia | O que fiz | Por que fiz |
|------------|-----------|-------------|
| **SQL** | `JOIN` entre 3 tabelas | Para cruzar informações de pacientes, médicos e especialidades |
| **SQL** | `GROUP BY` com `CASE` | Para criar faixas etárias e agrupar queixas |
| **SQL** | Subconsultas com `WITH` | Para organizar consultas complexas |
| **SQL** | `COUNT` com `CASE` | Para calcular taxas de cancelamento |
| **Python** | `random` + `datetime` | Para gerar dados sintéticos realistas |
| **Python** | `sqlite3` | Para criar e popular o banco |
| **Looker Studio** | Dashboard interativo | Para visualizar os resultados |

<br><br>

### 📊 Dashboard e Relatório :

   Dashboard interativo --> [Abrir dashboard](https://datastudio.google.com/reporting/621d8534-f442-473f-b0d0-ae7113ec707c) <br>
   Relatório em PDF --> [Relatório completo](Relatorio_da_analise/RELATÓRIO%20-%20AN%C3%81LISE%20HOSPITALAR.pdf) |

<br><br>

## ▶️ Como executar

| Passo | Comando |
|-------|---------|
| 1️⃣ Clone o repositório | `git clone https://github.com/Maisas21/HOSPITAL-Analise-de-dados.git` |
| 2️⃣ Instale as dependências | `pip install -r requirements.txt` |
| 3️⃣ Abra o banco | `Hospital.db` no SQLTools (VS Code) |
| 4️⃣ Execute as queries | Pasta `Queries/` |

<br><br>

Os prints de como as funcionam as 17 consultas SQL com seus respectivos resultados estão disponíveis na pasta [`print_queries/`](print_queries/).

<br>

----

### ⚠️ Observação

Este projeto utiliza dados sintéticos gerados para fins de estudo. As análises e insights refletem padrões encontrados nesse cenário simulado.

<br> 

----

**Maisa S.** – estudante de Análise e Desenvolvimento de Sistemas  

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/maisa-silva-a503a0320/)
