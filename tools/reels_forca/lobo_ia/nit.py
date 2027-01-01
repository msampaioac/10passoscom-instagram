# 512 -> 1080: leva a textura fina da foto original para cada quadro, seguindo o movimento (fluxo otico)
import sys,cv2,numpy as np
from multiprocessing import Pool
a=np.load(sys.argv[1]); src=cv2.imread('/tmp/w/L/aberta.png'); T=1080;Y0=40
ph=src[Y0:Y0+T,:,:].astype('float32'); s5=cv2.resize(ph,(512,512),interpolation=cv2.INTER_AREA); hf=ph-cv2.resize(s5,(T,T),interpolation=cv2.INTER_CUBIC)
g=lambda x:cv2.createCLAHE(3,(8,8)).apply(cv2.cvtColor(x.astype('uint8'),cv2.COLOR_BGR2GRAY)); gs=g(s5)
yy,xx=np.mgrid[0:T,0:T].astype('float32')
m=np.minimum.reduce([xx/60,(T-1-xx)/60,(T-1-yy)/90,yy/40]).clip(0,1)[...,None]; m=m*m*(3-2*m)
def q(i):
    f=a[i][:,:,::-1].astype('float32'); d=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
    w=cv2.GaussianBlur(d.calc(g(f),gs,None),(0,0),2); W=cv2.resize(w,(T,T))*T/512
    X,Y=xx+W[...,0],yy+W[...,1]; r=cv2.remap(s5,*[c.astype('float32') for c in cv2.split(np.dstack([np.mgrid[0:512,0:512][1],np.mgrid[0:512,0:512][0]])+w)],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    c=np.exp(-(cv2.GaussianBlur(abs(r-f).mean(2),(0,0),3)/14)**2); c=cv2.resize(c,(T,T))[...,None]
    o=cv2.resize(f,(T,T),interpolation=cv2.INTER_CUBIC); o=o+c*cv2.remap(hf,X,Y,cv2.INTER_LINEAR)+(1-c)*.6*(o-cv2.GaussianBlur(o,(0,0),2))
    k=src.astype('float32').copy(); k[Y0:Y0+T]=ph*(1-m)+o*m; return k.clip(0,255).astype('uint8')
if __name__=='__main__':
    import subprocess
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','25','-i','-','-c:v','libx264','-crf','14','-pix_fmt','yuv420p',sys.argv[2]],stdin=subprocess.PIPE)
    with Pool(4) as P:
        for i,k in enumerate(P.imap(q,range(len(a)))):
            p.stdin.write(k.tobytes())
            if i==int(len(a)*.35): cv2.imwrite(sys.argv[2]+'.png',k[150:1250])
    p.stdin.close(); p.wait()
