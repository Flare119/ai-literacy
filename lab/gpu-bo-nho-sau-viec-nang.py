"""Tiếp gpu-bo-nho-vi-sao-lech.py: cùng câu lệnh, model 3 tỷ viết nhanh chậm ra sao khi máy vừa làm việc nặng xong, và khi chương trình làm việc nặng ấy còn mở?
Việc nặng = đúng phần 1 và 2 của gpu-bo-nho.py (quét 4,3 GB bằng CPU và GPU, nhân ma trận).
AIL_MOT_MINH=1 python3 src/xep-hang.py --mot-minh <python có numpy, mlx> lab/gpu-bo-nho-sau-viec-nang.py"""
import json,os,sys,time,datetime,subprocess,urllib.request,statistics as st
if not os.environ.get("AIL_MOT_MINH"): sys.exit("Đo tốc độ thì máy phải rảnh. Chạy: AIL_MOT_MINH=1 python3 src/xep-hang.py --mot-minh ...")
H=os.path.dirname(os.path.abspath(__file__)); NANG=open(os.path.join(H,"gpu-bo-nho.py")).read().split("# 3. ")[0]
CAU="Kể một câu chuyện dài khoảng 500 chữ về một chuyến xe đêm từ Đà Lạt về Sài Gòn."
def goi(m,s,n=200):
    b={"model":m,"messages":[{"role":"user","content":CAU}],"stream":False,"options":{"temperature":1,"num_predict":n,"seed":s,"num_ctx":8192}}
    r=json.load(urllib.request.urlopen(urllib.request.Request("http://localhost:11434/api/chat",json.dumps(b).encode(),{"Content-Type":"application/json"}),timeout=600))
    return round(r["eval_count"]/r["eval_duration"]*1e9,1)
def nang(giu):   # giu: làm xong thì chương trình nằm yên chứ không thoát
    p=subprocess.Popen([sys.executable,"-c",NANG+'\nprint("XONG",flush=True)\n'+("time.sleep(400)" if giu else "")],stdout=subprocess.PIPE,text=True); t=time.time()
    for l in p.stdout:
        if l.startswith("XONG"): break
    if not giu: p.wait()
    print("việc nặng mất",round(time.time()-t),"giây",flush=True); return p
out={"do_ngay":datetime.datetime.now().isoformat(timespec="minutes"),"cau_lenh":CAU,"kq":[]}
def loat(ten,m,n):
    t=time.time(); x=[goi(m,s) for s in range(1,n+1)]; out["kq"].append({"tinh_huong":ten,"model":m,"tok_s":x,"trung_vi":st.median(x),"tai_may":round(os.getloadavg()[0],1)}); print(ten,m[:8],x,out["kq"][-1]["tai_may"],flush=True)
    json.dump(out,open(os.path.join(H,"gpu-bo-nho-sau-viec-nang.json"),"w"),ensure_ascii=False,indent=1)
N,L="qwen2.5:3b","qwen3:30b-a3b-instruct-2507"
goi(L,0,8); goi(N,0,8); time.sleep(20)
loat("nghỉ 20 giây",N,6)
nang(False); loat("ngay sau việc nặng, chương trình đã thoát",N,9)
time.sleep(60); loat("nghỉ thêm 60 giây",N,6)
p=nang(True); loat("ngay sau việc nặng, chương trình còn mở",N,9)
time.sleep(60); loat("chương trình còn mở, nghỉ 60 giây",N,6); loat("chương trình còn mở, nghỉ 60 giây",L,5)
p.kill(); p.wait(); time.sleep(5); loat("vừa đóng chương trình",N,6); loat("vừa đóng chương trình",L,5)
