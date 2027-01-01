import sys; sys.path.insert(0,'/tmp/lp/eu')
from base import *
import soundfile as sf, math, pickle, numpy as np, time
import torch.nn.functional as F
class So(pickle.Unpickler):          # aceita apenas numpy basico, nenhum outro codigo
    def find_class(self,m,n):
        if (m.split('.')[0]=='numpy' and n in('_reconstruct','ndarray','dtype','scalar','_frombuffer')) or (m,n)==('collections','OrderedDict'): return super().find_class(m,n)
        raise pickle.UnpicklingError(f'bloqueado: {m}.{n}')
torch.manual_seed(int(sys.argv[3])); t0=time.time(); N=float(sys.argv[2])
g,a=load_model('/tmp/lp/w/joy/mg.pt',CFG,'cpu','motion_generator'); print(a.fps,a.n_motions,a.n_prev_motions,a.audio_model,a.n_diff_steps,a.pad_mode,a.use_indicator)
x,_=sf.read('/tmp/lp/a16.wav',dtype='float32'); x=torch.tensor(x[:int(N*16000)] if N else x); nf=round(len(x)/640); x=F.pad(x,(1280,640))
L=a.n_motions*640; n=math.ceil(len(x)/L); x=F.pad(x,(0,n*L-len(x))); out=[]; pm=pa=nz=None
with torch.no_grad():
  for i in range(n):
    ind=torch.ones((1,a.n_motions)) if a.use_indicator else None
    w=x[i*L:(i+1)*L][None]; kw=dict(indicator=ind,cfg_mode='incremental',cfg_cond=None,cfg_scale=float(sys.argv[4]),dynamic_threshold=0)
    m,nz,pa=g.sample(w,**kw) if i==0 else g.sample(w,pm,pa,nz,**kw)
    pm=m[:,-a.n_prev_motions:].clone(); pa=pa[:,-a.n_prev_motions:]; out.append(m); print(i,round(time.time()-t0),flush=True)
m=torch.cat(out,1)[0]; T={k:torch.as_tensor(np.asarray(v)) for k,v in So(open('/tmp/lp/w/joy/mt.pkl','rb')).load().items()}
s=lambda c,k:c*(T['max_'+k]-T['min_'+k])+T['min_'+k]
r=dict(exp=(m[:,:63]*T['std_exp']+T['mean_exp']).reshape(-1,21,3),scale=s(m[:,63:64],'scale'),t=s(m[:,64:67],'t'),pitch=s(m[:,67:68],'pitch'),yaw=s(m[:,68:69],'yaw'),roll=s(m[:,69:70],'roll'))
np.savez(sys.argv[1],**{k:v.numpy() for k,v in r.items()}); print({k:(round(v.min().item(),3),round(v.max().item(),3)) for k,v in r.items()},m.shape,nf)
