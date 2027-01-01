# uso: ren.py mov.npz saida.npy fonte.png ini fim passo [ganho_boca ganho_pose]
import sys; sys.path.insert(0,'/tmp/lp/eu')
from base import *
import numpy as np,cv2,time
from src.utils.camera import get_rotation_matrix as R, headpose_pred_to_degree as D
torch.set_num_threads(4)
mv,out,src,i0,i1,st=sys.argv[1:7]; gb=float(sys.argv[7]) if len(sys.argv)>7 else 1; gp=float(sys.argv[8]) if len(sys.argv)>8 else .5
A='/tmp/lp/w/an/'; F,M,W_,G=[load_model(A+n+'.pth',CFG,'cpu',n) for n in('appearance_feature_extractor','motion_extractor','warping_module','spade_generator')]; S=load_model(A+'stitch.pth',CFG,'cpu','stitching_retargeting_module')
X0,Y0,T=0,40,1080
im=cv2.imread(src)[Y0:Y0+T,X0:X0+T,::-1]; I=torch.tensor(cv2.resize(im,(256,256),interpolation=cv2.INTER_AREA).astype('float32')/255).permute(2,0,1)[None]
m={k:torch.tensor(v) for k,v in np.load(mv).items()}
AC=lambda o:torch.autocast("cpu",dtype=torch.bfloat16,enabled=o)
import os; BF=os.environ.get("BF","")
with torch.no_grad():
  k=M(I); kp=k['kp'].reshape(1,-1,3); ex=k['exp'].reshape(1,-1,3); p,y,r=[D(k[n])[:,None] for n in('pitch','yaw','roll')]; Rs=R(p,y,r); sc=k['scale'][...,None]; t=k['t'].clone(); print('pose',p.item(),y.item(),r.item(),sc.item(),t)
  t[:,2]=0; f=F(I); xs=sc*(kp@Rs+ex)+t[:,None]
  ref=cv2.imread('/tmp/w/L/fechada.png')[Y0:Y0+T,X0:X0+T,::-1]; J=torch.tensor(cv2.resize(ref,(256,256),interpolation=cv2.INTER_AREA).astype('float32')/255).permute(2,0,1)[None]
  ef=M(J)['exp'].reshape(1,-1,3)                     # expressao de boca fechada, alvo neutro
  dexp=m['dexp']+m['abre'][:,:,None]*(ex-ef)*1.15*torch.tensor([float(j in(6,12,14,17,19,20)) for j in range(21)])[None,:,None]; dp,dy,dr,dt=m['pitch'],m['yaw'],m['roll'],m['t'].clone(); dt[:,2]=0
  L=[]; t0=time.time()
  for i in range(int(i0),int(i1),int(st)):
    Rd=R(dp[i:i+1],dy[i:i+1],dr[i:i+1])@Rs
    xd=sc*(kp@Rd+ef+gb*dexp[i:i+1])+t[:,None]+dt[i:i+1,None]
    z=S['stitching'](torch.cat([xs.reshape(1,-1),xd.reshape(1,-1)],1)); xd=xd+z[:,:63].reshape(1,21,3); xd[...,:2]+=z[:,63:65].reshape(1,1,2)
    with AC('W' in BF): w=W_(f,kp_source=xs,kp_driving=xd)['out']
    with AC('G' in BF): o=G(feature=w.float())[0].permute(1,2,0).clamp(0,1).float().numpy(); L.append((o*255).astype('uint8'))
  print(len(L),'quadros',time.time()-t0,'s')
np.save(out,np.stack(L)); n=min(len(L),12); q=[cv2.resize(x,(400,400)) for x in L[:n]]; q+=[q[0]*0]*(-n%6)
cv2.imwrite(out[:-4]+'.jpg',np.vstack([np.hstack(q[j:j+6]) for j in range(0,len(q),6)])[:,:,::-1])
