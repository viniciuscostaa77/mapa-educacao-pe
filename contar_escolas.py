import csv
from pathlib import Path

arquivo = Path(__file__).parent / "data/raw/Tabela_Escola_2025_V2.csv"
redes = {"1": "Federal", "2": "Estadual", "3": "Municipal"}
escolas_por_rede = {codigo: set() for codigo in redes}
codigos_sem_internet = set()
with arquivo.open(encoding="latin-1", newline="") as dados:
    for escola in csv.DictReader(dados, delimiter=";"):
        rede = escola["TP_DEPENDENCIA"]
        if escola["SG_UF"] == "PE" and escola["NO_MUNICIPIO"] == "Paulista" and rede in redes:
            escolas_por_rede[rede].add(escola["CO_ENTIDADE"])
            if escola["TP_SITUACAO_FUNCIONAMENTO"] == "1" and escola["IN_INTERNET"] == "0":
                codigos_sem_internet.add(escola["CO_ENTIDADE"])
                print(escola["CO_ENTIDADE"], "-", escola["NO_ENTIDADE"])

for codigo, nome in redes.items():
    print(f"{nome}: {len(escolas_por_rede[codigo])}")

total = sum(len(escolas) for escolas in escolas_por_rede.values())
print(f"Total: {total}")
print(f"Escolas que declararam estar sem internet: {len(codigos_sem_internet)}")
arquivo_matriculas = arquivo.parent / "Tabela_Matricula_2025_V2.csv"
total_matriculas = 0

with arquivo_matriculas.open(encoding="latin-1", newline="") as dados:
    for linha in csv.DictReader(dados, delimiter=";"):
        if linha["CO_ENTIDADE"] in codigos_sem_internet:
            quantidade = int(linha["QT_MAT_BAS"])
            total_matriculas += quantidade
            print(f"{linha['NO_ENTIDADE']}: {quantidade} matrículas")

print(f"Total de matrículas nas escolas sem internet: {total_matriculas}")