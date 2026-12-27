"""Danh sách đơn hàng ngày càng dài, hỏi mã của một đơn nằm ở đầu, giữa hoặc cuối danh sách. Mọi danh sách đều nằm gọn trong cửa sổ ngữ cảnh.
Chạy: python3 lab/ngu-canh-danh-sach.py <model>   ghi vào lab/ngu-canh-danh-sach.json, kèm nguyên văn từng câu trả lời ở trường goc"""
import json,re,sys,random,urllib.request,os,time
def call(m,q):
    b={"model":m,"messages":[{"role":"user","content":q}],"stream":False,"options":{"temperature":0,"num_predict":40}}
    return json.load(urllib.request.urlopen(urllib.request.Request(os.environ.get("OLLAMA","http://localhost:11434")+"/api/chat",json.dumps(b).encode(),{"Content-Type":"application/json"}),timeout=1800))
def doc_ma(t,don):
    """Mã model đưa ra: con số cuối cùng trong câu, bỏ số đơn nếu câu có nhắc lại nó. Bản chấm đầu tiên gom mọi chữ số nên tính oan câu trả lời trọn câu."""
    so=[k for k in re.findall(r"\d+",t) if k!=str(don)]; return so[-1] if so else ""
m=sys.argv[1]; f="lab/ngu-canh-danh-sach.json"; d=json.load(open(f)) if os.path.exists(f) else {"cau":"Danh sách đơn hàng và mã giao hàng:\nĐơn 1234: mã 56789\n...\n\nMã giao hàng của đơn 1234 là số mấy? Chỉ viết mã.","ket_qua":[]}
for n in (50,200,800,1600):
    if any((z["model"],z["so_don"])==(m,n) for z in d["ket_qua"]): continue
    r=random.Random(n); don=r.sample(range(1000,9999),n); ma=[r.randrange(10000,99999) for _ in don]
    ds="Danh sách đơn hàng và mã giao hàng:\n"+"\n".join(f"Đơn {a}: mã {b}" for a,b in zip(don,ma)); kq={}
    for ten,lo in (("đầu",0),("giữa",n//2-n//20),("cuối",n-n//10)):
        vt=r.sample(range(lo,lo+max(n//10,5)),min(20,max(n//10,5))); dung=lay=bia=0; doc=0; goc=[]
        for i in vt:
            g=call(m,f"{ds}\n\nMã giao hàng của đơn {don[i]} là số mấy? Chỉ viết mã."); x="".join(c for c in g["message"]["content"] if c.isdigit()); doc=g["prompt_eval_count"]; goc.append({"don":don[i],"vi_tri":i+1,"dap_an":ma[i],"tra_loi":g["message"]["content"]})
            x=doc_ma(g["message"]["content"],don[i])
            if x==str(ma[i]): dung+=1
            elif x.isdigit() and int(x) in ma: lay+=1
            else: bia+=1
        kq[ten]={"n":len(vt),"dung":dung,"lay_nham_don_khac":lay,"khac":bia,"goc":goc}
    d["ket_qua"]=[z for z in d["ket_qua"] if (z["model"],z["so_don"])!=(m,n)]+[{"model":m,"so_don":n,"token":doc,**kq}]
    json.dump(d,open(f,"w"),ensure_ascii=False,indent=1); print(m[:9],n,doc,{k:v["dung"] for k,v in kq.items()},flush=True)
