# limpa o movimento: cabeca lenta e sem trancos, boca fechada nas pausas, olhar contido
import sys,numpy as np,soundfile as sf
from scipy.ndimage import gaussian_filter1d as G, median_filter as MF
m=dict(np.load(sys.argv[1])); x,_=sf.read('/tmp/lp/a16.wav'); n=len(m['exp']); e=np.array([np.sqrt((x[i*640:(i+1)*640]**2).mean()) if (i+1)*640<=len(x) else 0 for i in range(n)])
v=G((np.convolve(e,np.ones(3)/3,'same')>.006).astype(float),1.2)            # 1 = falando, 0 = pausa
LIP=[6,12,14,17,19,20]; OLH=[11,13,15,16,18]; OUT=[i for i in range(21) if i not in LIP+OLH]
E=m['exp']; base=np.median(E[v<.1],0) if (v<.1).sum()>5 else E[:3].mean(0)
L=G(E,.7,axis=0)-base; S=G(MF(E,(5,1,1)),2.5,axis=0); S=S-np.median(S,0); O=G(MF(E,(3,1,1)),1.2,axis=0); O=O-np.median(O,0)
d=np.zeros_like(E); d[:,LIP]=(L-np.mean(L[v>.5],0))[:,LIP]*.6*v[:,None,None]; d[:,OUT]=S[:,OUT]*.8; d[:,OLH]=O[:,OLH]*.45; r={'dexp':d}
for k,lim in(('pitch',5),('yaw',7),('roll',4)):
    a=G(MF(m[k][:,0],9),6); a=a-np.median(a); r[k]=(lim*np.tanh(a*1.3/lim))[:,None]
import scipy.signal as sg
b=sg.butter(3,[250,1100],'band',fs=16000,output='sos'); y=sg.sosfiltfilt(b,x); E1=np.array([np.sqrt((y[max(0,i*640-160):(i+1)*640+160]**2).mean()) if i*640<len(y) else 0 for i in range(n)])
ref=np.percentile(E1[v>.5],90); a=np.clip((E1/ref)**.75,0,1.15); a=np.clip((a-.16)/.84,0,1.1)     # vogais abertas pesam mais
o=np.zeros(n); c=0
for i in range(n): c+= (a[i]-c)*(.62 if a[i]>c else .48); o[i]=c
r['abre']=(np.r_[o[1:],0]*v)[:,None]                                                  # boca 1 quadro antes do som
r['pitch']=r['pitch']+(G(o,4)[:,None]-o.mean())*-3
t=G(MF(m['t'],(9,1)),6,axis=0); r['t']=np.clip((t-np.median(t,0))*.2,-.02,.02)
np.savez(sys.argv[2],**{k:z.astype('float32') for k,z in r.items()}); print('salto max por quadro',{k:round(float(abs(np.diff(r[k],axis=0)).max()),3) for k in r})
