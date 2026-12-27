"""Vì sao cùng một model, cùng một máy mà lúc đo ra 100, lúc ra 73 token mỗi giây? Đổi từng điều kiện một, chạy xen kẽ hai vòng.
AIL_MOT_MINH=1 python3 src/xep-hang.py --mot-minh python3 lab/gpu-bo-nho-vi-sao-lech.py   (cần Ollama)"""
import json,os,sys,time,datetime,statistics as st,urllib.request
if not os.environ.get("AIL_MOT_MINH"): sys.exit("Đo tốc độ thì máy phải rảnh. Chạy: AIL_MOT_MINH=1 python3 src/xep-hang.py --mot-minh ...")
CAU="Kể một câu chuyện dài khoảng 500 chữ về một chuyến xe đêm từ Đà Lạt về Sài Gòn."
def goi(m,q,s,n=200,t=1,ctx=8192):
    b={"model":m,"messages":[{"role":"user","content":q}],"stream":False,"options":{"temperature":t,"num_predict":n,"seed":s,"num_ctx":ctx}}
    r=json.load(urllib.request.urlopen(urllib.request.Request("http://localhost:11434/api/chat",json.dumps(b).encode(),{"Content-Type":"application/json"}),timeout=600))
    return round(r["eval_count"]/r["eval_duration"]*1e9,1)
# tên: (nghỉ mấy giây trước mỗi lần, số token viết, nhiệt độ, câu hỏi khác nhau mỗi lần)
DK={"lien_tuc":(0,200,1,False),"nghi_10_giay":(10,200,1,False),"nhiet_do_0":(0,200,0,False),"cau_hoi_moi":(0,200,1,True),"viet_50_token":(0,50,1,False)}
O=os.path.join(os.path.dirname(os.path.abspath(__file__)),"gpu-bo-nho-vi-sao-lech.json"); out={"do_ngay":datetime.datetime.now().isoformat(timespec="minutes"),"cau_lenh":CAU,"num_ctx":8192,"kq":[]}
for m,ds in (("qwen2.5:3b",list(DK)),("qwen3:30b-a3b-instruct-2507",["lien_tuc","nghi_10_giay"])):
    goi(m,CAU,0,8); R={k:[] for k in ds}
    for v in range(2):
        for k in (ds if v==0 else ds[::-1]):
            ngh,n,t,moi=DK[k]; time.sleep(15); x=[]     # nghỉ 15 giây trước mỗi loạt, để loạt nào cũng bắt đầu như nhau
            for s in range(1,7):
                if s>1: time.sleep(ngh)
                x.append(goi(m,(f"Lần {v}{s}. " if moi else "")+CAU,s,n,t))
            R[k].append(x); print(m[:8],k,x,round(os.getloadavg()[0],1),flush=True)
    out["kq"]+=[{"model":m,"dieu_kien":k,"cac_loat":R[k],"lan_dau":[x[0] for x in R[k]],"trung_vi_lan_2_toi_6":round(st.median(sum((x[1:] for x in R[k]),[])),1)} for k in ds]
    json.dump(out,open(O,"w"),ensure_ascii=False,indent=1)
