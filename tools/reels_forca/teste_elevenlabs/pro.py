"""Versão de teste "profissional": pro.py PASTA {ev|folha t,.. saida|parte a b saida}"""
import sys,json,math,os
sys.path[:0]=['/home/user/10passoscom-instagram/tools/reels_forca','/home/user/10passoscom-instagram/tools/reels_dores']
arg=sys.argv[:]; P=arg[1]
import base
_r=base.recorte
def rec(n,j,y=205): im=_r(n,j,y); im.info['rec']=1; return im
base.recorte=rec
import reel_12 as M
from kit import *
import subprocess
from PIL import Image,ImageEnhance,ImageOps,ImageDraw,ImageFont,ImageFilter
C,caps,T=M.C,M.caps,M.T
TOT=T.dur+(0 if P.endswith('P2') else .5); N=int(TOT*FPS)
if arg[2]=='ev':
    ev=[]
    for c in C:
        for t,e in c['els']:
            if e.info.get('rec'): ev.append(('papel',t))
            else:
                if e.getchannel('A').getbbox() and any(True for _ in [0]):
                    b=e.getchannel('A').getbbox(); px=e.getpixel((b[0]+50,(b[1]+b[3])//2)) if b[2]-b[0]>880 else (0,)*4
                    if px[:3]==M.VERM[:3]: ev.append(('grave',t))
    ev+= [('grave',T('venceu'))]
    for q in ("Agora quem","Aí vem","E quando o","Por que","Juro e imposto","E na sua"): ev.append(('whoosh',T.corte(q)))
    json.dump(dict(dur=TOT,ev=sorted(ev,key=lambda x:x[1])),open(P+'/ev.json','w')); print(TOT,ev); sys.exit()
# vídeos no lugar de fotos: índice da foto -> (id, início)
VID={8069139:('7660187',.5),8640107:('6781906',.5),8428065:('8298286',3),35704478:('5089224',2),13977914:('14614813',1)}
DY={}  # deslocamento por foto; padrão 200
for c in C:
    if c['fundo'][1]==5410118:
        t=T('quanto foi pra imposto'); z=len(c['els'])
        c['els'][2]=(t,c['els'][2][1]); c['els'][3]=(t+.4,c['els'][3][1]); tot,ex=c['els'][3][1],c['els'][4][1]
    if c['fundo'][1]==8640107: c['els']+=[(c['ini'],tot),(c['ini'],ex)]
ease=lambda x:1-(1-min(1,max(0,x)))**3
for k,c in enumerate(C):
    c['ini']=round(c['ini']*FPS)/FPS; pid=c['fundo'][1]
    if pid in VID: c['v']=VID[pid]
    dy=DY.get(pid,200); L=[]
    for t,e in c['els']:
        b=e.getchannel('A').getbbox(); L.append((t,e.crop(b),b[0],b[1]+dy,e.info.get('rec',0)))
    c['L']=L
C[0]['ini']=0
for a,b in zip(C,C[1:]+[dict(ini=TOT)]): a['fim']=b['ini']
# degradê e vinheta
som=Image.new('L',(108,192))
for y in range(192):
    for x in range(108):
        v=.16+.50*max(0,1-y/55)+.62*max(0,(y-120)/72)+.22*(((x-54)/54)**2)
        som.putpixel((x,y),int(255*min(.86,v)))
som=som.resize((W,H),Image.BICUBIC); ESC=Image.new('RGB',(W,H),(8,20,29))
_f={}
def foto(k):
    if k not in _f:
        if len(_f)>2: _f.clear()
        _,pid,x,y=C[k]['fundo']; im=ImageOps.exif_transpose(Image.open(f'{P}/ph/L{pid}.jpg')).convert('RGB')
        r=W/H; cw=min(im.width,im.height*r); ch=cw/r
        a=max(0,min(im.width-cw,x*im.width-cw/2)); b=max(0,min(im.height-ch,y*im.height-ch/2))
        im=im.crop((int(a),int(b),int(a+cw),int(b+ch)))
        if im.width>1500: im=im.resize((1500,2667),Image.LANCZOS)
        _f[k]=im
    return _f[k]
def fundo(k,t):
    c=C[k]
    if 'v' in c:
        i=int((t-c['ini'])*FPS+.5)+1; im=Image.open(f"{P}/vf/{c['v'][0]}/{max(1,i):04d}.jpg").convert('RGB')
    else:
        d=max(2.5,c['fim']-c['ini']); p=(t-c['ini'])/d; f=foto(k); iw,ih=f.size
        z=1.02+.10*p if k%2==0 else 1.12-.10*p; a,b=iw/z,ih/z; mx=(iw-a)/2; dx=mx*.7*(p-.5)*2*(1 if k%4<2 else -1)
        im=f.resize((W,H),Image.BICUBIC,box=(mx+dx,(ih-b)/2,mx+dx+a,(ih-b)/2+b))
    im=ImageEnhance.Color(im).enhance(.72); im=ImageEnhance.Contrast(im).enhance(1.06)
    im.paste(ESC,(0,0),som); return im
FM=ImageFont.truetype(BOLD,34)
def quadro(n):
    t=n/FPS; k=max(i for i,c in enumerate(C) if c['ini']<=t+1e-6); c=C[k]; im=fundo(k,t); X=.24
    if k and t-c['ini']<X:
        q=(t-c['ini']+.04)/X
        if q<1: im=Image.blend(fundo(k-1,t),im,q)
    d=ImageDraw.Draw(im); d.text((540,196),'@10passoscom',font=FM,fill=(226,232,232),anchor='mm'); d.rectangle((505,228,575,232),fill=AMB)
    for t0,e,x,y,rec in c['L']:
        if t0>t+1e-6: continue
        q=t-t0+.04; a=min(1,q/.2)
        if rec:
            s=1+.14*(1-ease(q/.32))+.008*max(0,q-.32)
            if s!=1: 
                g=e.resize((round(e.width*s),round(e.height*s)),Image.BICUBIC)
            else: g=e
            px,py=x-(g.width-e.width)//2,y-(g.height-e.height)//2
        else: g=e; px,py=x,y+round(46*(1-ease(q/.36)))
        m=g.getchannel('A')
        if a<1: m=m.point(lambda v:int(v*a))
        im.paste(g.convert('RGB'),(px,py),m)
    for a,b,_,tile,pos in caps:
        if a<=t+1e-6<b: im.paste(tile,pos,tile)
    f=min(1,(t+.04)/.2) if t<.2 else min(1,(TOT-t)/.35)
    return im if f>=1 else Image.blend(Image.new('RGB',(W,H),(8,20,29)),im,max(0,f))
if __name__=='__main__':
    if arg[2]=='vf':
        for c in C:
            if 'v' in c:
                o=f"{P}/vf/{c['v'][0]}"; os.makedirs(o,exist_ok=True); n=int((c['fim']-c['ini']+.5)*FPS)+3
                subprocess.run(['ffmpeg','-v','error','-y','-ss',str(c['v'][1]),'-i',f"{P}/v/{c['v'][0]}.mp4",'-vf',f'fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H}','-frames:v',str(n),'-q:v','2',o+'/%04d.jpg'],check=True); print(c['v'],n,len(os.listdir(o)))
    elif arg[2]=='folha':
        ts=[float(x) for x in arg[3].split(',')] if arg[3]!='c' else [min(c['fim']-.3,max(t for t,*_ in c['L'])+.6) for c in C]
        s=Image.new('RGB',(9*220,(len(ts)+8)//9*391))
        for j,t in enumerate(ts): s.paste(quadro(int(t*FPS)).resize((220,391),Image.LANCZOS),(j%9*220,j//9*391))
        s.save(arg[4])
    elif arg[2]=='parte':
        a,b=int(arg[3]),int(arg[4])
        w=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-threads','1','-preset','medium','-crf','19','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',arg[5]],stdin=subprocess.PIPE)
        for n in range(a,b): w.stdin.write(quadro(n).tobytes())
        w.stdin.close(); assert w.wait()==0
    elif arg[2]=='n': print(N)
