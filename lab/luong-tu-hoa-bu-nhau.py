"""Sai số từng trọng số có bù nhau khi cộng lại không? Nhân ma trận Whisper gốc và bản nén với cùng đầu vào, so kết quả. Kèm các ví dụ tính tay của bài.
Chạy: ../../tools/flux-local/.venv/bin/python lab/luong-tu-hoa-bu-nhau.py"""
import glob,json,os,numpy as np
from safetensors import safe_open
D=os.path.dirname(os.path.abspath(__file__)); f=glob.glob(os.path.expanduser("~/.cache/huggingface/hub/models--openai--whisper-large-v3-turbo/snapshots/*/model.safetensors"))[0]
with safe_open(f,"np") as s: W=s.get_tensor("model.decoder.layers.0.fc1.weight").astype(np.float64)
def nen(W,b,g=32):
    x=W.reshape(-1,g); M=2**(b-1)-1; h=np.abs(x).max(1,keepdims=True)/M; h[h==0]=1
    return (np.clip(np.round(x/h),-M,M)*h).reshape(W.shape)
rms=lambda x:np.sqrt((x**2).mean()); r=np.random.default_rng(0); out={"kq":[],"cong":[]}
X=r.normal(size=(1280,64)); Xd=np.abs(X)
for b in (8,4,3,2):
    N=nen(W,b); out["kq"].append({"bit":b,"trong_so":round(100*rms(N-W)/rms(W),2),"dau_ra_ngau_nhien":round(100*rms((N-W)@X)/rms(W@X),2),"dau_ra_toan_duong":round(100*rms((N-W)@Xd)/rms(W@Xd),2)})
E=nen(W,4)-W
for n in (1,4,32,256,1280):
    e=E[:,:n]; out["cong"].append({"so_sai_so_cong_lai":n,"neu_don_het_mot_phia":round(float(np.abs(e).sum(1).mean()),4),"that_su":round(float(np.abs(e.sum(1)).mean()),4)})
m=np.array(json.load(open(f"{D}/luong-tu-hoa.json"))["mau_32"]); s=np.abs(m).max()/7; q=np.round(m/s); print("s",s,"số về 0:",int((q==0).sum()))
for i in (26,0,22,19,1,13): print(i,m[i],round(m[i]/s,2),int(q[i]),round(q[i]*s,5),round(q[i]*s-m[i],5))
print("tổng 32 sai số",round(float((q*s-m).sum()),5),"tổng trị tuyệt đối",round(float(np.abs(q*s-m).sum()),5))
for x in out["kq"]+out["cong"]: print(x)
json.dump(out,open(f"{D}/luong-tu-hoa-bu-nhau.json","w"),ensure_ascii=False,indent=1)
