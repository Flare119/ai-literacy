"""Lượng tử hoá đối xứng một ma trận trọng số thật (whisper-large-v3-turbo) ở 2-8 bit, ba cách chia nhóm.
Chạy: ../../tools/flux-local/.venv/bin/python lab/luong-tu-hoa.py"""
import glob,json,os,numpy as np
from safetensors import safe_open
f=glob.glob(os.path.expanduser("~/.cache/huggingface/hub/models--openai--whisper-large-v3-turbo/snapshots/*/model.safetensors"))[0]
name="model.decoder.layers.0.fc1.weight"
with safe_open(f,"np") as s:
    W=s.get_tensor(name).astype(np.float64); dt=str(s.get_slice(name).get_dtype())
def q(x,b,g):
    n=x.size//g*g; y=x.reshape(-1)[:n].reshape(-1,g); m=2**(b-1)-1
    sc=np.abs(y).max(1,keepdims=True)/m; sc[sc==0]=1
    r=np.clip(np.round(y/sc),-m,m)*sc
    return float(np.sqrt(((y-r)**2).mean()/(y**2).mean())*100)
res={"model":"openai/whisper-large-v3-turbo","ma_tran":name,"kich_thuoc":list(W.shape),"kieu_goc":dt,"so_trong_so":int(W.size),
 "do_lech_chuan":float(W.std()),"lon_nhat":float(np.abs(W).max()),"bang":[]}
for b in range(2,9): res["bang"].append({"bit":b,"ca_ma_tran":round(q(W,b,W.size),2),"nhom_128":round(q(W,b,128),2),"nhom_32":round(q(W,b,32),2)})
row=W[100,:32]; res["mau_32"]=[round(float(v),5) for v in row]
for k,v in res.items():
    if k!="mau_32": print(k,v)
json.dump(res,open("lab/luong-tu-hoa.json","w"),ensure_ascii=False,indent=1)
