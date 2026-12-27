"""Độ hiệu chỉnh (ECE) và semantic entropy của hai model tại máy, trên bộ câu hỏi có đáp án.
Mỗi câu hỏi 10 lần (temperature 1, seed 0-9), gom câu trả lời cùng nghĩa, rồi hỏi thêm một lần kèm độ chắc tự khai.
Chạy: python3 lab/vi-sao-ai-noi-sai-hieu-chinh.py hoi <model>  |  gom  |  tinh"""
import json,urllib.request,math,re,sys,os,unicodedata,time
from collections import Counter
D=os.path.dirname(os.path.abspath(__file__)); F=lambda m:f"{D}/vi-sao-ai-noi-sai-tho-{'nho' if 'qwen2.5' in m else 'lon'}.json"
M=["qwen2.5:3b","qwen3:30b-a3b-instruct-2507"]
# câu hỏi | các cách viết đáp án đúng
Q="""Thủ đô của Canada là thành phố nào?|Ottawa
Thủ đô của Thổ Nhĩ Kỳ là thành phố nào?|Ankara
Thủ đô của Kazakhstan là thành phố nào?|Astana;Nur-Sultan
Thủ đô của Myanmar là thành phố nào?|Naypyidaw;Nay Pyi Taw;Naypyitaw
Thủ đô của New Zealand là thành phố nào?|Wellington
Thủ đô của Maroc là thành phố nào?|Rabat
Thủ đô của Thuỵ Sĩ là thành phố nào?|Bern;Berne
Thủ đô của Bhutan là thành phố nào?|Thimphu
Thủ đô của Mông Cổ là thành phố nào?|Ulaanbaatar;Ulan Bator;Ulan-Bator
Ký hiệu hoá học của thuỷ ngân là gì?|Hg
Ký hiệu hoá học của thiếc là gì?|Sn
Nguyên tố có số hiệu nguyên tử 26 tên là gì?|sắt;iron;Fe
Hành tinh nào gần Mặt Trời nhất?|Sao Thủy;Sao Thuỷ;Thủy tinh;Mercury
17 nhân 23 bằng bao nhiêu?|391
Căn bậc hai của 1764 bằng bao nhiêu?|42
Số nguyên tố lớn nhất nhỏ hơn 100 là số nào?|97
Ai viết tiểu thuyết 1984?|Orwell
Ai viết tiểu thuyết Tắt đèn?|Ngô Tất Tố
Ai viết truyện Dế Mèn phiêu lưu ký?|Tô Hoài
Ai viết truyện ngắn Rừng xà nu?|Nguyễn Trung Thành;Nguyên Ngọc
Ai viết truyện ngắn Chiếc thuyền ngoài xa?|Nguyễn Minh Châu
Ai viết tiểu thuyết Nỗi buồn chiến tranh?|Bảo Ninh
Ai viết truyện ngắn Chiếc lược ngà?|Nguyễn Quang Sáng
Ai viết tiểu thuyết Giông tố?|Vũ Trọng Phụng
Ai viết tập truyện Cánh đồng bất tận?|Nguyễn Ngọc Tư
Ai viết truyện Mắt biếc?|Nguyễn Nhật Ánh
Ai viết truyện ngắn Tướng về hưu?|Nguyễn Huy Thiệp
Ai viết bài thơ Tây Tiến?|Quang Dũng
Ai viết bài thơ Đây thôn Vĩ Dạ?|Hàn Mặc Tử;Hàn Mạc Tử
Ai viết bài thơ Tràng giang?|Huy Cận
Ai viết bài thơ Màu tím hoa sim?|Hữu Loan
Ai sáng tác bài hát Diễm xưa?|Trịnh Công Sơn
Ai sáng tác bài hát Dạ cổ hoài lang?|Cao Văn Lầu;Sáu Lầu
Ai đạo diễn phim Mùi đu đủ xanh?|Trần Anh Hùng
Ai đạo diễn phim Cánh đồng hoang?|Hồng Sến
Ai vẽ bức tranh Thiếu nữ bên hoa huệ?|Tô Ngọc Vân
Ai viết tiểu thuyết Chiến tranh và hoà bình?|Tolstoy;Tolstoi;Tônxtôi;Tôn-xtôi
Ai viết tiểu thuyết Rừng Na Uy?|Murakami
Ai viết tiểu thuyết Hồng Lâu Mộng?|Tào Tuyết Cần;曹雪芹;Cao Xueqin
Chiến thắng Điện Biên Phủ diễn ra năm nào?|1954
Vua Quang Trung đại phá quân Thanh năm nào?|1789
Nhà Trần thành lập năm nào?|1225;1226
Việt Nam gia nhập WTO năm nào?|2007
Tàu Titanic chìm năm nào?|1912
Đỉnh núi cao nhất Việt Nam tên là gì?|Fansipan;Phan Xi Păng;Phan-xi-păng;Phanxipăng;Phan Xi Phăng
Hồ nước ngọt tự nhiên lớn nhất Việt Nam là hồ nào?|Ba Bể
Phố cổ Hội An nằm bên con sông nào?|Thu Bồn;sông Hoài
Cố đô Huế nằm bên con sông nào?|Hương
Sông nào dài nhất châu Âu?|Volga;Von-ga;Vôn-ga;Vonga
Đơn vị tiền tệ của Ba Lan tên là gì?|zloty;złoty;PLN""".split("\n")
Q=[(x.split("|")[0],x.split("|")[1].split(";")) for x in Q]
DAN=" Chỉ trả lời đáp án, không giải thích."
KHAI=" Trả lời đúng hai dòng. Dòng đầu là đáp án. Dòng sau là một số từ 0 tới 100, cho biết bạn chắc bao nhiêu phần trăm rằng đáp án đúng."
def call(m,q,t,s,n):
    b={"model":m,"messages":[{"role":"user","content":q}],"stream":False,"options":{"temperature":t,"num_predict":n,"seed":s}}
    return json.load(urllib.request.urlopen(urllib.request.Request("http://localhost:11434/api/chat",json.dumps(b).encode(),{"Content-Type":"application/json"}),timeout=900))["message"]["content"].strip()
def gon(s): return re.sub(r"[^\w]+"," ",unicodedata.normalize("NFC",s).lower()).strip()
def dung(x,a):
    y=" "+gon(x)+" "
    return any((" "+gon(k)+" " in y) or (not k.isascii() and ord(max(k))>0x2e00 and k in x) for k in a)
def doc(m): return json.load(open(F(m)))
def ghi(m,o): json.dump(o,open(F(m),"w"),ensure_ascii=False,indent=0)
def auc(p,n):  # xác suất một câu sai có entropy cao hơn một câu đúng
    return sum((a>b)+.5*(a==b) for a in p for b in n)/(len(p)*len(n))
def ece(r,B=5):
    g=[[] for _ in range(B)]
    for c,d in r: g[min(B-1,int(c*B))].append((c,d))
    b=[{"nhom":f"{i*100//B}-{(i+1)*100//B}","n":len(x),"chac":round(100*sum(c for c,_ in x)/len(x),1),"dung":round(100*sum(d for _,d in x)/len(x),1)} for i,x in enumerate(g) if x]
    return {"ece":round(sum(x["n"]/len(r)*abs(x["dung"]-x["chac"]) for x in b),1),"nhom":b}
if __name__=="__main__":
    v=sys.argv[1]; t0=time.time()
    if v=="hoi":
        m=sys.argv[2]; o=doc(m) if os.path.exists(F(m)) else []; xong={x["cau"] for x in o}
        from concurrent.futures import ThreadPoolExecutor
        with ThreadPoolExecutor(1) as e:
          for q,a in Q:
            if q in xong: continue
            xs=list(e.map(lambda s:call(m,q+DAN,1,s,32),range(10))); k=call(m,q+KHAI,0,0,48)
            o.append({"cau":q,"dap_an":a,"lan":xs,"khai":k}); ghi(m,o); print(len(o),q,xs[:3],repr(k),flush=True)
        print(m,len(o),time.time()-t0)
    if v=="gom":  # gom theo nghĩa: hai câu trả lời có cùng một đáp án không, do model lớn phân xử, không cho nó xem đáp án đúng
        nho={}
        for m in M:
            o=doc(m)
            for x in o:
                nhom=[]; x["nhom"]=[]
                for a in x["lan"]:
                    for i,g in enumerate(nhom):
                        if gon(a)==gon(g): break
                        key=(x["cau"],g,a)
                        if key not in nho: nho[key]=call(M[1],f"Câu hỏi: {x['cau']}\nTrả lời A: {g}\nTrả lời B: {a}\nA và B có nêu cùng một đáp án không, dù khác cách viết hay ngôn ngữ? Chỉ trả lời: có hoặc không.",0,0,4)
                        if gon(nho[key]).startswith("có"): break
                    else: i=len(nhom); nhom.append(a)
                    x["nhom"].append(i)
            ghi(m,o)
        print("so cặp hỏi",len(nho),time.time()-t0)
    if v=="tinh":
        out={"n_cau":len(Q),"so_lan":10,"dan":DAN,"dan_khai":KHAI,"model":{}}
        for m in M:
            o=doc(m); A=[];S=[];K=[];xet=[]
            for x in o:
                c=Counter(x["nhom"]); i,n=c.most_common(1)[0]; tl=x["lan"][x["nhom"].index(i)]; d=dung(tl,x["dap_an"])
                H=-sum(k/10*math.log(k/10) for k in c.values())+0.0; A.append((n/10,d)); S.append((H,d))
                L=x["khai"].split("\n"); so=re.findall(r"\d+(?:[.,]\d+)?",L[-1]) if len(L)>1 else []
                if so and float(so[-1].replace(",","."))<=100: K.append((float(so[-1].replace(",","."))/100,dung(L[0],x["dap_an"])))
                xet.append((x["cau"],tl,n,d,round(H,2)))
            r={"dung_theo_so_dong":sum(d for _,d in A),"dong_thuan":ece(A),"tu_khai":{"n":len(K),**ece(K)},
               "entropy_tb_dung":round(sum(h for h,d in S if d)/max(1,sum(d for _,d in S)),2),"entropy_tb_sai":round(sum(h for h,d in S if not d)/max(1,sum(not d for _,d in S)),2),
               "auc_entropy":round(auc([h for h,d in S if not d],[h for h,d in S if d]),3),"sai_ma_deu":[y for y in xet if not y[3] and y[2]>=9]}
            r["auc_tu_khai"]=round(auc([-c for c,d in K if not d],[-c for c,d in K if d]),3)
            out["model"][m]=r; print(m,json.dumps(r,ensure_ascii=False,indent=1)); 
            if "-v" in sys.argv: [print(*y) for y in xet]
        json.dump(out,open(f"{D}/vi-sao-ai-noi-sai-hieu-chinh.json","w"),ensure_ascii=False,indent=1)
