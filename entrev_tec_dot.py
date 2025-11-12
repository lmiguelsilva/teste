import csv

# 1. cursos.csv
cursos = [
    ["ID_CURSO", "NOME_CURSO", "CATEGORIA_CURSO"],
    [101, "Python para Iniciantes", "Programação"],
    [102, "SQL para Análise de Dados", "Ciência de Dados"],
    [103, "Fundamentos de Marketing Digital", "Negócios"],
    [104, "Design de UI/UX com Figma", "Design"],
    [105, "Machine Learning Aplicado", "Ciência de Dados"],
    [106, "Gestão de Projetos Ágeis", "Negócios"],
]

with open("cursos.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerows(cursos)


# 2. inscricoes_marketing.csv
inscricoes = [
    ["ID_INSCRICAO", "ID_ALUNO", "ID_CURSO", "DATA_INSCRICAO", "PRECO_PAGO", "CANAL_MARKETING"],
    [5001, 1, 102, "2025-01-15", 59.90, "Google Ads"],
    [5002, 2, 101, "2025-01-18", 49.90, "Social Media"],
    [5003, 3, 103, "2025-01-20", 79.90, "Orgânico"],
    [5004, 4, 101, "2025-02-02", 49.90, "E-mail"],
    [5005, 5, 104, "2025-02-05", 99.90, "Google Ads"],
    [5006, 1, 105, "2025-02-10", 129.90, "E-mail"],
    [5007, 6, 106, "2025-02-12", 89.90, "Social Media"],
    [5008, 7, 101, "2025-02-15", 59.90, "Orgânico"],
    [5009, 8, 103, "2025-03-01", 79.90, "Google Ads"],
    [5010, 2, 102, "2025-03-05", 59.90, "E-mail"],
    [5011, 9, 104, "2025-03-08", 99.90, "Orgânico"],
    [5012, 10, 105, "2025-04-10", 129.90, "Social Media"],
    [5013, 3, 104, "2025-04-12", 89.90, "Google Ads"],
    [5014, 4, 102, "2025-05-20", 59.90, "Orgânico"],
    [5015, 1, 101, "2025-06-01", 59.90, "E-mail"],
]

with open("inscricoes_marketing.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerows(inscricoes)


# 3. conclusoes.csv
conclusoes = [
    ["ID_INSCRICAO", "DATA_CONCLUSAO"],
    [5001, "2025-02-25"],
    [5002, "2025-03-10"],
    [5003, "2025-03-22"],
    [5005, "2025-04-15"],
    [5007, "2025-04-01"],
    [5008, "2025-04-18"],
    [5010, "2025-05-05"],
    [5012, "2025-06-20"],
]

with open("conclusoes.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerows(conclusoes)


print("Arquivos CSV criados com sucesso!")
