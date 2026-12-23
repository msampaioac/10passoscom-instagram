"""Copia um carrossel APROVADO para posts/06_carrosseis e inclui a linha na agenda.

Uso, na raiz do repositório:
  python tools/carrosseis/agendar.py NUMERO nome-curto AAAA-MM-DD pasta_do_carrossel

A pasta precisa ter slide_01.jpg em diante e LEGENDA.txt (descrição com 5 hashtags na última linha).
O horário é sempre 17h no Acre (19h em Brasília, 22h UTC). Nada é gravado se alguma conferência falhar.
"""
import csv
import datetime
import glob
import os
import shutil
import sys

if len(sys.argv) != 5:
    sys.exit(__doc__)
numero, nome, dia, origem = sys.argv[1:]
datetime.date.fromisoformat(dia)
identificador = f"car-{numero}"
quando_utc = f"{dia}T22:00:00Z"
destino = f"posts/06_carrosseis/{numero}_{nome}"


def conferir(certo, mensagem):
    if not certo:
        sys.exit(f"Não agendado: {mensagem}")


slides = sorted(glob.glob(os.path.join(origem, "slide_*.jpg")))
conferir(5 <= len(slides) <= 7, f"são de 5 a 7 slides, e a pasta tem {len(slides)}")
with open(os.path.join(origem, "LEGENDA.txt"), encoding="utf-8") as f:
    legenda = f.read().strip()
conferir(len(legenda) <= 2200, "a descrição passa de 2.200 caracteres")
hashtags = legenda.split("\n")[-1].split()
conferir(len(hashtags) == 5 and all(h.startswith("#") for h in hashtags), "a última linha precisa ter 5 hashtags")
with open("agenda.csv", encoding="utf-8", newline="") as f:
    texto = f.read()
linhas = list(csv.DictReader(texto.splitlines(keepends=True)))
conferir(identificador not in {r["id"] for r in linhas}, f"{identificador} já está na agenda")
conferir(quando_utc not in {r["quando_utc"] for r in linhas}, f"já existe um post em {dia} às 17h no Acre")
conferir(not os.path.exists(destino), f"a pasta {destino} já existe")

os.makedirs(destino)
for arquivo in slides:
    shutil.copy(arquivo, destino)
with open(f"{destino}/LEGENDA.md", "w", encoding="utf-8") as f:
    f.write(legenda + "\n")
with open("agenda.csv", "a", encoding="utf-8", newline="") as f:
    if not texto.endswith("\n"):
        f.write("\n")
    csv.writer(f, lineterminator="\n").writerow(
        [identificador, f"{dia} 19:00", quando_utc, "06_carrosseis", destino, legenda])
print(f"{identificador} agendado para {dia}, 17h no Acre: {destino}")
