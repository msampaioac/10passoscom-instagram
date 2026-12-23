"""Publica no Instagram os posts da agenda.csv cujo horário já chegou.

Uso: python publicar.py [--dry-run] [--preparar PASTA]
O campo "arquivo" da agenda aceita uma imagem, um vídeo .mp4 ou, para carrossel,
uma pasta com slide_01.jpg, slide_02.jpg... (2 a 10 imagens).
--preparar monta o carrossel da PASTA na API e confere, SEM publicar.
Variáveis: IG_TOKEN (token do Instagram, guardado como segredo no GitHub),
           IMG_BASE (URL pública da pasta do repositório; o workflow preenche).
"""
import csv, glob, json, os, sys, time, datetime, urllib.request, urllib.parse

IG_ID_FIXO = "17841470691727084"  # @10passoscom
def _api():
    # Token do Instagram (IG...) usa graph.instagram.com; token da Meta/Facebook (EAA...) usa graph.facebook.com
    t = os.environ.get("IG_TOKEN", "")
    return "https://graph.facebook.com/v24.0" if t.startswith("EAA") else "https://graph.instagram.com/v24.0"

def conta():
    if os.environ.get("IG_TOKEN", "").startswith("EAA"):
        d = chamar("GET", IG_ID_FIXO, fields="id,username")
        return d["id"], d.get("username")
    d = chamar("GET", "me", fields="user_id,username")
    return d["user_id"], d.get("username")
AGENDA, FEITOS = "agenda.csv", "publicados.csv"
MAX_ATRASO_H = 20   # não publica post atrasado mais que isso (evita rajada)
MAX_POR_RODADA = 2

def chamar(metodo, caminho, **params):
    params["access_token"] = os.environ["IG_TOKEN"]
    dados = urllib.parse.urlencode(params).encode()
    url = f"{_api()}/{caminho}"
    if metodo == "GET":
        req = urllib.request.Request(url + "?" + dados.decode())
    else:
        req = urllib.request.Request(url, data=dados, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        raise SystemExit(f"Erro da API ({e.code}) em {caminho}: {e.read().decode()[:500]}")

def feitos():
    if not os.path.exists(FEITOS):
        return set()
    with open(FEITOS, encoding="utf-8") as f:
        return {r["id"] for r in csv.DictReader(f)}

def registrar(post, media_id):
    novo = not os.path.exists(FEITOS)
    with open(FEITOS, "a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if novo:
            w.writerow(["id", "quando_brasilia", "arquivo", "media_id", "publicado_utc"])
        w.writerow([post["id"], post["quando_brasilia"], post["arquivo"], media_id,
                    datetime.datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ")])

def slides(pasta):
    fotos = sorted(glob.glob(f"{pasta}/slide_*.jpg"))
    if not 2 <= len(fotos) <= 10:
        raise SystemExit(f"Carrossel {pasta} precisa ter de 2 a 10 slides; tem {len(fotos)}")
    return fotos

def url_publica(arquivo):
    return f"{os.environ['IMG_BASE']}/{urllib.parse.quote(arquivo)}"

def esperar(container, nome, tentativas=30):
    for _ in range(tentativas):
        st = chamar("GET", container, fields="status_code").get("status_code")
        if st == "FINISHED":
            return
        if st in ("ERROR", "EXPIRED"):
            raise SystemExit(f"Falha ao preparar {nome}: {st}")
        time.sleep(5)
    raise SystemExit(f"Falha ao preparar {nome}: tempo esgotado")

def montar_carrossel(ig, fotos, legenda, nome):
    filhos = [chamar("POST", f"{ig}/media", image_url=url_publica(f),
                     is_carousel_item="true")["id"] for f in fotos]
    for f in filhos:
        esperar(f, nome)
    c = chamar("POST", f"{ig}/media", media_type="CAROUSEL",
               children=",".join(filhos), caption=legenda)
    esperar(c["id"], nome)
    return c["id"]

def main():
    if "--preparar" in sys.argv:
        pasta = sys.argv[sys.argv.index("--preparar") + 1].strip("/")
        # Pasta sem slides numerados: testa com as 3 primeiras imagens dela.
        fotos = slides(pasta) if glob.glob(f"{pasta}/slide_*.jpg") else sorted(glob.glob(f"{pasta}/*.jpg"))[:3]
        if not fotos:
            raise SystemExit(f"Nenhuma imagem .jpg em {pasta}")
        ig, nome = conta()
        montar_carrossel(ig, fotos, "teste", pasta)
        print(f"[teste] carrossel de {len(fotos)} slides aceito pela API para @{nome}. Nada foi publicado.")
        return
    dry = "--dry-run" in sys.argv
    agora = datetime.datetime.now(datetime.timezone.utc)
    with open(AGENDA, encoding="utf-8") as f:
        agenda = list(csv.DictReader(f))
    ja = feitos()
    devidos = []
    for p in agenda:
        quando = datetime.datetime.fromisoformat(p["quando_utc"].replace("Z", "+00:00"))
        if p["id"] in ja or quando > agora:
            continue
        if agora - quando > datetime.timedelta(hours=MAX_ATRASO_H):
            print(f"PULADO (atrasado demais): {p['id']} {p['arquivo']}")
            continue
        devidos.append(p)
    prox = min((p for p in agenda if p["id"] not in ja and
                datetime.datetime.fromisoformat(p["quando_utc"].replace("Z", "+00:00")) > agora),
               key=lambda p: p["quando_utc"], default=None)
    print(f"Agora {agora:%Y-%m-%d %H:%M} UTC. Publicados: {len(ja)}/{len(agenda)}. Devidos agora: {len(devidos)}.")
    if prox:
        print(f"Próximo: {prox['id']} em {prox['quando_brasilia']} (Brasília) - {prox['arquivo']}")
    if dry:
        base = os.environ.get("IMG_BASE", "")
        for p in devidos[:MAX_POR_RODADA]:
            print(f"[teste] publicaria {p['id']}: {base}/{p['arquivo']}")
        if os.environ.get("IG_TOKEN"):
            _, nome = conta()
            print(f"[teste] token válido para @{nome}")
        return
    if not devidos:
        return
    ig, _ = conta()
    for p in devidos[:MAX_POR_RODADA]:
        if os.path.isdir(p["arquivo"]):
            c = montar_carrossel(ig, slides(p["arquivo"]), p["legenda"], p["id"])
            m = chamar("POST", f"{ig}/media_publish", creation_id=c)
            registrar(p, m["id"])
            print(f"PUBLICADO {p['id']} ({p['arquivo']}) media_id={m['id']}")
            continue
        url = f"{os.environ['IMG_BASE']}/{urllib.parse.quote(p['arquivo'])}"
        if p["arquivo"].lower().endswith(".mp4"):
            c = chamar("POST", f"{ig}/media", media_type="REELS", video_url=url,
                       caption=p["legenda"], share_to_feed="true")
            tentativas = 120   # vídeo demora mais para processar (até 10 min)
        else:
            c = chamar("POST", f"{ig}/media", image_url=url, caption=p["legenda"])
            tentativas = 30
        for _ in range(tentativas):
            st = chamar("GET", c["id"], fields="status_code").get("status_code")
            if st == "FINISHED":
                break
            if st in ("ERROR", "EXPIRED"):
                raise SystemExit(f"Falha ao preparar {p['id']}: {st}")
            time.sleep(5)
        m = chamar("POST", f"{ig}/media_publish", creation_id=c["id"])
        registrar(p, m["id"])
        print(f"PUBLICADO {p['id']} ({p['arquivo']}) media_id={m['id']}")

if __name__ == "__main__":
    main()
