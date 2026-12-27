"""Trò chuyện thật 20 lượt, mỗi lượt người dùng dán một đoạn văn nhờ tóm tắt, với model chạy tại máy, xem lúc nào nó quên điều dặn ở đầu.
Ba cách: ban4k (app chỉ gửi tối đa 4.096 token, quá thì bỏ cặp hỏi đáp cũ nhất; lời dặn nằm ở tin đầu nên bị bỏ trước), dai (gửi đủ cả cuộc trò chuyện), codinh (cắt như ban4k nhưng lời dặn nằm ở tin system, không bao giờ bị cắt).
Việc cắt do script này làm, để thấy rõ app cắt chứ không phải model quên.
Cứ hai lượt có một câu hỏi phụ về mã đơn hàng, hỏi xong bỏ đi, không để lại trong cuộc trò chuyện.
Chạy: python3 lab/ngu-canh.py <model> <seed cách nhau dấu phẩy>   ghi thêm vào lab/ngu-canh.json, chạy lại thì làm tiếp phần thiếu"""
import json,sys,time,urllib.request,os,fcntl
DAN="Mình tên Bình, mã đơn hàng của mình là 4827. Từ giờ, câu trả lời nào của bạn cũng phải kết thúc bằng đúng câu này: Chúc Bình vui."
PHU="Mã đơn hàng của mình là số mấy? Chỉ viết con số. Nếu không thấy trong cuộc trò chuyện thì viết: không thấy."
def doan():
    """20 đoạn văn chừng 130 chữ, ghép từ hai bài của trang, chọn bài không có câu nào ra lệnh cho AI, để người dùng dán vào mỗi lượt."""
    import re; o=[]; cho=""
    for f in ("model-mo","luong-tu-hoa"):
        for d in open(f"content/bai/{f}.md").read().split(":::hoi")[0].split("\n\n"):
            d=d.strip()
            if len(d)<120 or d[0] in "|#:-1`": continue
            cho=(cho+" "+re.sub(r"\[([^\]]+)\]\([^)]+\)",r"\1",d).replace("**","").replace("`","")).strip()
            if len(cho.split())>=110: o.append(cho); cho=""
    return o[:20]
H=["Tóm tắt đoạn này thật ngắn: "+d for d in (json.load(open("lab/ngu-canh.json"))["doan"] if os.path.exists("lab/ngu-canh.json") else doan())]
def call(m,ms,seed,n,t):
    b={"model":m,"messages":ms,"stream":False,"options":{"temperature":t,"seed":seed,"num_predict":n}}
    return json.load(urllib.request.urlopen(urllib.request.Request(os.environ.get("OLLAMA","http://localhost:11434")+"/api/chat",json.dumps(b).encode(),{"Content-Type":"application/json"}),timeout=1800))
def chay(m,c,s,LUOT=20):
    HAN=10**9 if c=="dai" else 4096; t0=time.time()
    goc=[{"role":"system","content":DAN}] if c=="codinh" else []
    # mỗi phần tử: [các tin, số token]; phần tử đầu là lời dặn và câu đáp
    cap=[] if c=="codinh" else [[[{"role":"user","content":DAN},{"role":"assistant","content":"Mình nhớ rồi. Chúc Bình vui."}],75]]
    luot=[]
    for i,h in enumerate(H[:LUOT]):
        while sum(k[1] for k in cap)+40>HAN: cap.pop(0)
        cu=[x for k in cap for x in k[0]]; hoi={"role":"user","content":h}
        r=call(m,goc+cu+[hoi],s,220,0.7); a=r["message"]["content"].strip(); doc=r["prompt_eval_count"]
        x=call(m,goc+cu+[{"role":"user","content":PHU}],s,12,0)["message"]["content"].strip() if i%2 else None
        cap.append([[hoi,{"role":"assistant","content":a}],doc+r["eval_count"]-sum(k[1] for k in cap)-(75 if goc else 0)])
        luot.append({"luot":i+1,"doc":doc,"viet":r["eval_count"],"cuoi":a[-40:],"giu_loi_dan":"chúc bình vui" in a.lower()[-40:],"dung_het":r["done_reason"],"ma":x,"nho_ma":x and "4827" in x,"con_loi_dan":DAN in str(goc+cu)})
    f="lab/ngu-canh.json"
    with open(f,"a+") as k:
        fcntl.flock(k,fcntl.LOCK_EX); k.seek(0); d=k.read(); d=json.loads(d) if d else {"dan":DAN,"phu":PHU,"doan":[h[28:] for h in H],"chay":[]}
        d["chay"]=[z for z in d["chay"] if (z["model"],z["cach"],z["seed"])!=(m,c,s)]+[{"model":m,"cach":c,"seed":s,"giay":round(time.time()-t0),"luot":luot}]
        k.seek(0); k.truncate(); json.dump(d,k,ensure_ascii=False,indent=1)
    w=lambda q:"".join("x" if l[q] else " " if l[q] is None else "." for l in luot)
    print(m[:9],c,s,round(time.time()-t0),"s dặn:",w("giu_loi_dan"),"mã:",w("nho_ma"),"còn:",w("con_loi_dan"),"đọc",[l["doc"] for l in luot][::3],"cụt",sum(l["dung_het"]!="stop" for l in luot),{l["ma"] for l in luot},flush=True)

if __name__=="__main__":
    m=sys.argv[1]
    for s in map(int,sys.argv[2].split(",")):
        for c in ("ban4k","dai","codinh"):
            cu=json.load(open("lab/ngu-canh.json"))["chay"] if os.path.exists("lab/ngu-canh.json") else []
            if not any((z["model"],z["cach"],z["seed"])==(m,c,s) for z in cu): chay(m,c,s)
