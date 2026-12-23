"""Junta os slides de um carrossel em uma imagem só, para aprovação.

Uso: python tools/carrosseis/previa.py pasta_do_carrossel   (precisa do Pillow)
"""
import glob
import os
import sys

from PIL import Image

pasta = sys.argv[1].rstrip("/\\")
slides = sorted(glob.glob(os.path.join(pasta, "slide_*.jpg")))
if not slides:
    sys.exit(f"Nenhum slide_*.jpg em {pasta}")
largura, altura, espaco, colunas = 432, 540, 16, 4
linhas = -(-len(slides) // colunas)
folha = Image.new("RGB", (colunas * (largura + espaco) + espaco, linhas * (altura + espaco) + espaco), "#C8C8C8")
for i, arquivo in enumerate(slides):
    x = espaco + (i % colunas) * (largura + espaco)
    y = espaco + (i // colunas) * (altura + espaco)
    folha.paste(Image.open(arquivo).resize((largura, altura), Image.LANCZOS), (x, y))
destino = os.path.join(pasta, f"PREVIA_{os.path.basename(pasta)}.jpg")
folha.save(destino, quality=92)
print(destino)
