"""Đo ba thứ trên máy này: băng thông đọc bộ nhớ (CPU 1 luồng, CPU nhiều luồng, GPU), tốc độ nhân ma trận, và tốc độ ra chữ của hai model qua Ollama.
Kèm theo: đọc phần đầu file GGUF để tính mỗi token phải đọc bao nhiêu byte trọng số.
Chạy: tools/flux-local/.venv/bin/python lab/gpu-bo-nho.py   (cần numpy, mlx, Ollama)"""
import os,sys
if not os.environ.get("AIL_MOT_MINH"): sys.exit("Đo tốc độ thì máy phải rảnh. Chạy: AIL_MOT_MINH=1 python3 src/xep-hang.py --mot-minh ...")
os.environ["VECLIB_MAXIMUM_THREADS"]="1"
import json,time,struct,os,urllib.request,datetime,statistics as st,subprocess
from concurrent.futures import ThreadPoolExecutor
import numpy as np, mlx.core as mx
out={"do_ngay":datetime.datetime.now().isoformat(timespec="minutes"),"tai_may":os.getloadavg()}
med=lambda f,n=9:(lambda x:{"trung_vi":round(st.median(x),1),"thap":round(min(x),1),"cao":round(max(x),1)})([f() for _ in range(n)])
# 1. băng thông đọc: cộng dồn một mảng 4 GB, to hơn mọi bộ nhớ đệm
N=2**30; a=np.ones(N,np.float32); GB=a.nbytes/1e9
def cpu(k):
    p=np.array_split(a,k)
    with ThreadPoolExecutor(k) as e:
        t=time.perf_counter(); list(e.map(lambda x:float(np.dot(x,x)),p)); return GB/(time.perf_counter()-t)
bt={"cpu_1_luong":med(lambda:cpu(1),5)}
for k in(4,8,15): bt[f"cpu_{k}_luong"]=med(lambda:cpu(k))
del a
g=mx.ones((N,),mx.float32); mx.eval(g)
def gpu():
    t=time.perf_counter(); mx.eval(mx.max(g)); return GB/(time.perf_counter()-t)
gpu(); bt["gpu"]=med(gpu,15); del g; mx.clear_cache(); out["bang_thong_GB_s"]=bt; print(bt,flush=True)
# 2. nhân ma trận
n=4096; r=np.random.default_rng(0); A=r.random((n,n),np.float32); B=r.random((n,n),np.float32)
def vong():   # Python thuần, từng phép một, cỡ 128
    m=128; X=A[:m,:m].tolist(); Y=B[:m,:m].tolist(); t=time.perf_counter()
    for i in range(m):
        for j in range(m):
            s=0.0
            for k in range(m): s+=X[i][k]*Y[k][j]
    return 2*m**3/(time.perf_counter()-t)/1e9
def c():   # chạy ở tiến trình riêng, để CPU được dùng mọi luồng (phần đo băng thông ở trên đã khoá numpy ở 1 luồng)
    k=f"import numpy as np,time;r=np.random.default_rng(0);A=r.random(({n},{n}),np.float32);B=r.random(({n},{n}),np.float32);A@B;t=time.perf_counter();A@B;print(2*{n}**3/(time.perf_counter()-t)/1e9)"
    return float(subprocess.run([sys.executable,"-c",k],capture_output=True,text=True,env={x:y for x,y in os.environ.items() if x!="VECLIB_MAXIMUM_THREADS"}).stdout)
Ga,Gb=mx.array(A),mx.array(B); mx.eval(Ga,Gb)
def gg():
    t=time.perf_counter(); mx.eval(Ga@Gb); return 2*n**3/(time.perf_counter()-t)/1e9
gg(); f=lambda x:[round(v,3) for v in (x,)][0]
out["nhan_ma_tran_ty_phep_tinh_s"]={"python_tung_phep":f(st.median(vong() for _ in range(5))),"cpu_numpy":med(c),"gpu_mlx":med(gg)}; print(out["nhan_ma_tran_ty_phep_tinh_s"],flush=True)
del Ga,Gb; mx.clear_cache()
# 3. mỗi token đọc bao nhiêu: đọc danh sách tensor trong GGUF
def gguf(p):
    h=open(p,"rb"); R=lambda q:struct.unpack("<"+q,h.read(struct.calcsize("<"+q)))[0]
    S=lambda:h.read(R("Q")).decode("utf8","replace"); T={0:"B",1:"b",2:"H",3:"h",4:"I",5:"i",6:"f",7:"?",10:"Q",11:"q",12:"d"}
    def V(t): return S() if t==8 else ([V(e) for e,c in [(R("I"),R("Q"))] for _ in range(c)] if t==9 else R(T[t]))
    assert h.read(4)==b"GGUF"; R("I"); nt,nk=R("Q"),R("Q"); kv={}
    for _ in range(nk): k=S(); kv[k]=V(R("I"))
    ts=[]
    for _ in range(nt): na=S(); d=[R("Q") for _ in range(R("I"))]; ts.append((na,d,R("I"),R("Q")))
    al=kv.get("general.alignment",32); base=(h.tell()+al-1)//al*al; end=os.path.getsize(p)-base; ts.sort(key=lambda x:x[3])
    return kv,[(x[0],(ts[i+1][3] if i+1<len(ts) else end)-x[3]) for i,x in enumerate(ts)]
def path(m):
    s=subprocess.run(["ollama","show",m,"--modelfile"],capture_output=True,text=True).stdout
    return [l[5:].strip() for l in s.splitlines() if l.startswith("FROM /")]
M=["qwen2.5:3b","qwen3:30b-a3b-instruct-2507"]
CAU="Kể một câu chuyện dài khoảng 500 chữ về một chuyến xe đêm từ Đà Lạt về Sài Gòn."
def call(m,q,s,n=200):
    b={"model":m,"messages":[{"role":"user","content":q}],"stream":False,"options":{"temperature":1,"num_predict":n,"seed":s,"num_ctx":8192}}
    return json.load(urllib.request.urlopen(urllib.request.Request("http://localhost:11434/api/chat",json.dumps(b).encode(),{"Content-Type":"application/json"}),timeout=600))
DAI="Tóm tắt đoạn sau trong ba câu.\n"+"Chuyến xe rời bến lúc mười giờ đêm, trời mưa nhẹ, trên xe có hai mươi hành khách và một thùng hoa. "*120
out["cau_lenh"]=CAU; out["model"]=[]
for m in M:
    P=path(m); full=0; tok=0
    for p in P:
        kv,ts=gguf(p); tong=sum(s for _,s in ts); full+=tong; ar=kv["general.architecture"]
        ne,nu=kv.get(ar+".expert_count",0),kv.get(ar+".expert_used_count",0)
        vis=sum(s for t,s in ts if t.startswith(("v.","mm."))); exp=sum(s for t,s in ts if "_exps" in t); emb=sum(s for t,s in ts if t=="token_embd.weight" and any(x[0]=="output.weight" for x in ts))
        tok+=0 if ar=="clip" else tong-vis-emb-exp+(exp*nu/ne if ne else 0)
    call(m,CAU,0,8); d=[];pr=[]
    for s in range(1,10): r=call(m,CAU,s); d.append(r["eval_count"]/r["eval_duration"]*1e9)
    for s in range(1,6): r=call(m,f"Lần {s}. "+DAI,s,4); pr.append(r["prompt_eval_count"]/r["prompt_eval_duration"]*1e9); npr=r["prompt_eval_count"]
    x={"model":m,"file_GB":round(full/1e9,2),"doc_moi_token_GB":round(tok/1e9,2),"chuyen_gia":[ne,nu],"tok_s":[round(v,1) for v in d],"trung_vi":round(st.median(d),1),"doc_cau_hoi_tok_s":round(st.median(pr)),"token_cau_hoi_dai":npr}
    x["tran_ly_thuyet"]=round(bt["gpu"]["trung_vi"]/x["doc_moi_token_GB"]); out["model"].append(x); print(x,flush=True)
out["tai_may_cuoi"]=os.getloadavg(); json.dump(out,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"gpu-bo-nho.json"),"w"),ensure_ascii=False,indent=1)
