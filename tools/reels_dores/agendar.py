"""Agenda um Reel aprovado da série Dores do MEI e atualiza a tabela da série e o guia.

  python tools/reels_dores/agendar.py NN AAAA-MM-DD descricao.txt

Rodar na raiz do repositório, só depois da aprovação do Marcelo e com o vídeo
já em posts/07_reels_dores/dor_NN.mp4. Horário: 18h do Acre (23h UTC).
"""
import csv, io, os, re, sys
n, dia, desc = int(sys.argv[1]), sys.argv[2], sys.argv[3]
ident, arq = f"dor-{n:02d}", f"posts/07_reels_dores/dor_{n:02d}.mp4"
assert os.path.isfile(arq), arq
raw = open("agenda.csv", "rb").read().decode("utf-8")
nl = "\r\n" if "\r\n" in raw else "\n"
antes = list(csv.DictReader(io.StringIO(raw, newline="")))
utc = f"{dia}T23:00:00Z"
assert not any(r["id"] == ident or r["quando_utc"] == utc for r in antes), "id ou horário já usado"
legenda = open(desc, encoding="utf-8").read().strip()
assert len(re.findall(r"#\w+", legenda)) == 5, "a descrição precisa de 5 hashtags"
nova = dict(id=ident, quando_brasilia=f"{dia} 20:00", quando_utc=utc, serie="07_reels_dores", arquivo=arq, legenda=legenda)
assert set(nova) == set(antes[0])
b = io.StringIO(newline="")
csv.DictWriter(b, list(antes[0]), lineterminator=nl).writerow(nova)
p = "docs/SERIE_DORES_DO_MEI_50_REELS.md"; s = open(p, encoding="utf-8").read()
linha = f"| {n} | Gravado, em aprovação | | |"; assert s.count(linha) == 1, linha
g = "docs/PADRAO_PRODUCAO_REELS_MEI.md"; guia = open(g, encoding="utf-8").read()
ini = guia.index(f"**Série “Dores do MEI”, Reel {n:02d} "); fim = guia.index("\n", ini)
pend = "gravado e montado; **aguarda aprovação do Marcelo, sem data na fila**."; assert guia[ini:fim].count(pend) == 1, pend
br = "/".join(reversed(dia.split("-")))
open("agenda.csv", "wb").write((raw + ("" if raw.endswith("\n") else nl) + b.getvalue()).encode())
depois = list(csv.DictReader(open("agenda.csv", encoding="utf-8", newline="")))
assert depois[:-1] == antes and depois[-1] == nova, "a agenda antiga mudou"
open(p, "w", encoding="utf-8").write(s.replace(linha, f"| {n} | Aprovado e agendado | {br} | `{ident}` |"))
feito = f"aprovado pelo Marcelo. Fila `{ident}`, {br} às 18h Acre (20h Brasília, 23h UTC), arquivo `{arq}`; demais posts preservados."
open(g, "w", encoding="utf-8").write(guia[:ini] + guia[ini:fim].replace(pend, feito) + guia[fim:])
print(f"{ident}: {br} às 18h do Acre; agenda com {len(depois)} itens")
