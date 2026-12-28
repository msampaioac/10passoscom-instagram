import docx,re,json
from docx.shared import Inches
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from dados import R,U,CTA
CU=[("Os recortes são artes nossas","As manchetes foram escritas por nós a partir do dado, e a fonte aparece em cada recorte. Não usamos nome, logotipo nem página de nenhum jornal."),
("Carne bovina","A liderança vale para 2025, segundo o relatório do USDA de outubro de 2026 (12,6 milhões de toneladas). A ABIEC calculou 12,35 milhões, também em 1º lugar. A Conab estimou 11,38 milhões de toneladas, abaixo dos Estados Unidos. Por isso, o texto sempre diz “em 2025”."),
("800 milhões de pessoas","É uma estimativa da Embrapa, com dados de 2019 e 2020, e inclui os brasileiros."),
("Seis em cada dez empresas","O IBGE acompanhou empresas abertas em 2017 até 2022 e não inclui MEI. O estudo de consultoria é do próprio Sebrae e usa outra base, então os dois percentuais não devem ser comparados."),
("Agricultura familiar","Os números são do Censo Agropecuário de 2017."),
("Antes de gravar","Conferir se saiu dado mais novo de empregos e exportações.")]
INTRO="São 10 roteiros de até 1 minuto, 5 sobre empreendedorismo e 5 sobre o agro, com 20 recortes no estilo de jornal. A fala é direta com o empresário, seja MEI, Ltda ou outro tipo de empresa. Cada roteiro traz dois dados com fonte, uma lição prática e a descrição completa com 5 hashtags."
D=docx.Document()
def link(p,t,u):
    r=D.part.relate_to(u,'http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink',is_external=True)
    h=OxmlElement('w:hyperlink');h.set(qn('r:id'),r);x=OxmlElement('w:r');y=OxmlElement('w:t');y.text=t;x.append(y);h.append(x);p._p.append(h)
D.add_heading("Série de Reels: a força de quem empreende e produz",1)
D.add_paragraph("27 de dezembro de 2026"); D.add_paragraph(INTRO)
D.add_heading("Como fica no vídeo",2); D.add_paragraph("Montagem de amostra. As fotos de fundo mudam em cada Reel."); D.add_picture("am.jpg",width=Inches(6.2))
md=[f"# Série de Reels: a força de quem empreende e produz\n\nSituação em 27/12/2026: roteiros em revisão pelo Marcelo. Nada gravado, nada na agenda.\n\n{INTRO}\n\nRecortes em `tools/reels_forca/recortes/NN_1.webp` e `NN_2.webp`; gerador em `tools/reels_forca/`."]
for i,r in enumerate(R,1):
    if i in(1,6): D.add_heading("Empreendedorismo" if i==1 else "Agro",2); md.append("## "+("Empreendedorismo" if i==1 else "Agro"))
    D.add_heading(f"{i}. {r['t']}",3)
    D.add_heading("Roteiro",4); D.add_paragraph(r['f']+" "+CTA)
    D.add_heading("Recortes na tela",4); D.add_picture(f"par_{i:02d}.jpg",width=Inches(6.2))
    p=D.add_paragraph("Fontes: "); ks=list(dict.fromkeys(c[5] for c in r['c']))
    if i==8: pass
    if i==10: pass
    for n,k in enumerate(ks):
        if n: p.add_run("; ")
        link(p,*U[k])
    D.add_heading("Descrição",4)
    for l in r['d'].split("\n"):
        if l.strip(): D.add_paragraph(l)
    D.add_paragraph(r['h'])
    md.append(f"### {i}. {r['t']}\n\n**Roteiro:** {r['f']} {CTA}\n\n**Fontes:** "+"; ".join(f"[{U[k][0]}]({U[k][1]})" for k in ks)+"\n\n**Descrição:**\n\n```text\n"+r['d']+"\n\n"+r['h']+"\n```")
D.add_heading("Cuidados com os dados",2); md.append("## Cuidados com os dados\n")
for a,b in CU:
    p=D.add_paragraph(style="List Bullet"); p.add_run(a+": ").bold=True; p.add_run(b); md.append(f"- **{a}:** {b}")
D.save("serie.docx"); open("serie.md","w").write("\n\n".join(md)+"\n")
