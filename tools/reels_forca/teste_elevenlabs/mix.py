
import json,sys,subprocess
P,voz,sai=sys.argv[1:4]; e=json.load(open(P+'/ev.json')); D=e['dur']; ini=max(0,145-D)
arq=dict(papel='som/papel.mp3',grave='som/grave.mp3',whoosh='som/whoosh.mp3'); g=dict(papel=6,grave=3,whoosh=-9); at=dict(papel=0,grave=.02,whoosh=.2)
cmd=['ffmpeg','-v','error','-y','-i',voz,'-ss',str(ini),'-i','som/mus.mp3']; f=[]
f.append(f'[0:a]aresample=48000,aformat=channel_layouts=stereo,loudnorm=I=-17:TP=-2:LRA=7,aresample=48000,apad=whole_dur={D},asplit[v][k]')
f.append(f'[1:a]aresample=48000,volume=-12dB,equalizer=f=2500:t=q:w=1:g=-4,afade=t=in:d=1.2,afade=t=out:st={D-1.0}:d=1.0[m0];[m0][k]sidechaincompress=threshold=0.03:ratio=3:attack=25:release=450[m]')
n=[]
for i,(t,s) in enumerate([(max(0,t-at[s]),s) for s,t in e['ev']]):
    cmd+=['-i',arq[s]]; f.append(f'[{i+2}:a]aresample=48000,aformat=channel_layouts=stereo,volume={g[s]}dB,adelay={int(t*1000)}:all=1[e{i}]'); n.append(f'[e{i}]')
f.append('[v][m]'+''.join(n)+f'amix=inputs={len(n)+2}:normalize=0:duration=longest,atrim=0:{D},volume=0.8dB,alimiter=limit=0.84:level=0,aresample=48000[o]')
subprocess.run(cmd+['-filter_complex',';'.join(f),'-map','[o]','-c:a','pcm_s16le',sai],check=True)
