import csv
from pathlib import Path

arquivo = Path(__file__).parent / "data/raw/Tabela_Escola_2025_V2.csv"
redes = {"1": "Federal", "2": "Estadual", "3": "Municipal"}
escolas_por_rede = {codigo: set() for codigo in redes}

with arquivo.open(encoding="latin-1", newline="") as dados:
    for escola in csv.DictReader(dados, delimiter=";"):
        rede = escola["TP_DEPENDENCIA"]
        if escola["SG_UF"] == "PE" and escola["NO_MUNICIPIO"] == "Paulista" and rede in redes:
            escolas_por_rede[rede].add(escola["CO_ENTIDADE"])

for codigo, nome in redes.items():
    print(f"{nome}: {len(escolas_por_rede[codigo])}")

total = sum(len(escolas) for escolas in escolas_por_rede.values())
print(f"Total: {total}")
