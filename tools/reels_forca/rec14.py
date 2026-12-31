import json,os,sys,random
# Recortes do Reel 14 (A barbearia da esquina): arte e resumo nossos, com fonte real. Não imitam página nem logo de jornal.
U=dict(a=("Carmelo Mesa-Lago (em Rebelión) e CubaNet",""),b=("Dzieje.pl e Super Express (Polônia)",""),c=("China Daily, 09/12/2018, e Diário do Povo, 27/06/2025",""),d=("Associated Press, em Diario Libre, 20/08/2021",""))
R=[None]*13+[dict(c=[
("Cuba, 1968","Governo toma os pequenos negócios do país","55.636","negócios, como mercearias, lavanderias e sapatarias",None,"a"),
("Polônia, 1947 a 1949","Lojas privadas somem em dois anos","Mais de 50 mil","lojas privadas a menos depois da “batalha do comércio”",None,"b"),
("China, 1978 a 2025","Economia abre e o negócio próprio volta","185 milhões","de negócios privados em maio de 2025. Em 1978, eram 140 mil autônomos",None,"c"),
("Cuba, 2021","Pequena empresa volta a ser permitida","53 anos","depois do confisco de 1968",None,"d")])]
def torn(w,h,seed):
    rnd=random.Random(seed);p=[]
    for x in range(0,w+1,14): p.append((x,rnd.uniform(0,9)))
    for y in range(14,h,60): p.append((w-rnd.uniform(0,3),y))
    for x in range(w,-1,-14): p.append((x,h-rnd.uniform(0,13)))
    for y in range(h-14,0,-60): p.append((rnd.uniform(0,3),y))
    return "polygon("+",".join(f"{a:.1f}px {b:.1f}px" for a,b in p)+")"
def graf(g):
    if not g: return ""
    if g[0]=="dez":
        o=""
        for i in range(10):
            k=max(0,min(1,g[1]-i))
            o+=f"<i style='background:linear-gradient(90deg,#790909 {k*100:.0f}%,#d3c7a8 {k*100:.0f}%)'></i>"
        return f"<div class=dez>{o}</div>"
    m=max(v for _,v,_ in g[1])
    return "<div class=bs>"+"".join(f"<div class=b><span>{a}</span><em><u style='width:{v/m*100:.1f}%;background:{'#790909' if j==0 else '#8b8778'}'></u></em><b>{t}</b></div>" for j,(a,v,t) in enumerate(g[1]))+"</div>"
F="file:///tmp/ig/forca/node_modules/@fontsource"
CSS=f"""@font-face{{font-family:P;font-weight:900;src:url({F}/playfair-display/files/playfair-display-latin-900-normal.woff2)}}
@font-face{{font-family:P;font-weight:700;src:url({F}/playfair-display/files/playfair-display-latin-700-normal.woff2)}}
@font-face{{font-family:L;font-weight:600;src:url({F}/libre-franklin/files/libre-franklin-latin-600-normal.woff2)}}
@font-face{{font-family:L;font-weight:800;src:url({F}/libre-franklin/files/libre-franklin-latin-800-normal.woff2)}}
*{{font-variant-numeric:lining-nums;box-sizing:border-box;margin:0}}body{{background:transparent;padding:40px 30px;width:1040px}}
#s{{filter:drop-shadow(0 14px 18px rgba(0,0,0,.5));transform:rotate(var(--r));width:960px}}
#p{{width:960px;padding:44px 52px 40px;background:linear-gradient(100deg,#f3ead2,#efe4c6 45%,#f5eedb);color:#17140f}}
.k{{display:flex;justify-content:space-between;font:800 30px L;letter-spacing:.09em;text-transform:uppercase;border-top:7px solid #17140f;border-bottom:2px solid #17140f;padding:12px 0}}
.k i{{font-style:normal;color:#790909}}h1{{font:900 66px/1.06 P;margin:24px 0 18px;text-wrap:balance}}
.n{{font:900 108px/1.12 P;color:#790909;white-space:nowrap}}.n span{{background:linear-gradient(transparent 58%,#ffb600aa 58%,#ffb600aa 92%,transparent 92%)}}
.l{{font:600 39px/1.3 L;margin-top:14px;text-wrap:pretty}}.dez{{display:flex;gap:10px;margin-top:26px}}.dez i{{flex:1;height:54px}}
.bs{{margin-top:26px}}.b{{display:flex;align-items:center;gap:16px;font:600 33px L;margin-top:12px}}.b span{{width:290px}}.b em{{flex:1;height:38px}}.b u{{display:block;height:38px}}.b b{{font:800 36px L;width:165px;white-space:nowrap}}
.f{{font:600 28px L;border-top:2px solid #17140f;margin-top:28px;padding-top:14px}}"""
os.makedirs("rec",exist_ok=True)
out=[]
for i,r in enumerate(R,1):
    if not r: continue
    for j,(k,h,n,l,g,s) in enumerate(r["c"],1):
        rot=[-1.6,1.3][(i+j)%2]
        out.append(dict(n=f"{i:02d}_{j}",html=f"<meta charset=utf-8><style>{CSS}</style><div id=s style='--r:{rot}deg'><div id=p><div class=k><span>{k}</span><i>História</i></div><h1>{h}</h1><div class=n><span>{n}</span></div><div class=l>{l}</div>{graf(g)}<div class=f>Resumo nosso. Fonte: {U[s][0]}</div></div></div>",clips={H:torn(960,H,i*10+j) for H in range(400,1200)}))
json.dump(out,open("rec.json","w"))
