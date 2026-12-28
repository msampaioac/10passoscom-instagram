"""Agenda um Reel aprovado da série A força do Brasil e atualiza a tabela da série.

  python tools/reels_forca/agendar.py NN AAAA-MM-DD descricao.txt

Rodar na raiz do repositório, só depois da aprovação do Marcelo e com o vídeo
já em posts/08_reels_forca/for_NN.mp4. Horário: 12h do Acre (17h UTC).
"""
import csv, io, os, re, sys
n, dia, desc = int(sys.argv[1]), sys.argv[2], sys.argv[3]
ident, arq = f"for-{n:02d}", f"posts/08_reels_forca/for_{n:02d}.mp4"
assert os.path.isfile(arq), arq
raw = open("agenda.csv", "rb").read().decode("utf-8")
nl = "\r\n" if "\r\n" in raw else "\n"
antes = list(csv.DictReader(io.StringIO(raw, newline="")))
utc = f"{dia}T17:00:00Z"
assert not any(r["id"] == ident or r["quando_utc"] == utc for r in antes), "id ou horário já usado"
legenda = open(desc, encoding="utf-8").read().strip()
assert len(re.findall(r"#\w+", legenda)) == 5, "a descrição precisa de 5 hashtags"
nova = dict(id=ident, quando_brasilia=f"{dia} 14:00", quando_utc=utc, serie="08_reels_forca", arquivo=arq, legenda=legenda)
assert set(nova) == set(antes[0])
b = io.StringIO(newline="")
csv.DictWriter(b, list(antes[0]), lineterminator=nl).writerow(nova)
p = "docs/SERIE_FORCA_DO_BRASIL_10_REELS.md"; s = open(p, encoding="utf-8").read()
linha = f"| {n} | Gravado, em aprovação | | |"; assert s.count(linha) == 1, linha
br = "/".join(reversed(dia.split("-")))
open("agenda.csv", "wb").write((raw + ("" if raw.endswith("\n") else nl) + b.getvalue()).encode())
depois = list(csv.DictReader(open("agenda.csv", encoding="utf-8", newline="")))
assert depois[:-1] == antes and depois[-1] == nova, "a agenda antiga mudou"
open(p, "w", encoding="utf-8").write(s.replace(linha, f"| {n} | Aprovado e agendado | {br} | `{ident}` |"))
print(f"{ident}: {br} às 12h do Acre; agenda com {len(depois)} itens")
