# Carrega o JoyVASA (MIT) em CPU; o codificador de audio e adaptado a versao instalada do transformers.
import sys,types,torch,yaml,argparse; sys.path.insert(0,'/tmp/lp/joy')
import transformers.models.hubert.modeling_hubert as H
import src.modules.wav2vec2 as W
class HM(H.HubertModel):
    def forward(self,x,output_fps=25,frame_num=None,**k):
        f=self.feature_extractor(x)
        if frame_num is not None: f=f[:,:,:round(frame_num*50/output_fps)]
        f=W.linear_interpolation(f,50,output_fps,output_len=frame_num).transpose(1,2)
        o=self.encoder(self.feature_projection(f))
        return types.SimpleNamespace(last_hidden_state=o[0])
import src.modules.hubert as hb
class Load:
    @staticmethod
    def from_pretrained(p): return HM.from_pretrained('/tmp/lp/w/hub')
hb.HubertModel=Load
from src.utils.helper import load_model
CFG=yaml.safe_load(open('/tmp/lp/joy/src/config/models.yaml'))
torch.serialization.add_safe_globals([argparse.Namespace, (__import__("pathlib").PosixPath,"pathlib.PosixPath")])   # torch.load segue no modo restrito (weights_only)
