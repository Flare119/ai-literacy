"""Hai bộ đề, mỗi bộ 20 việc nhỏ tiếng Việt, đáp án máy chấm được. Hai model, hai lời dặn.
Bộ A để sửa lời dặn, bộ B cùng loại việc nhưng đổi dữ liệu, chỉ mở ra chạy khi đã chốt.
temperature 0 một lần (để ghép cặp) và temperature 1 năm lần (để thấy điểm nhảy bao nhiêu).
Chạy: python3 lab/tu-kiem-thu.py"""
import json,re,urllib.request,datetime,sys,unicodedata
import os,threading
# Cả hai model gọi qua Ollama. Câu trả lời thô lưu dần vào tu-kiem-thu-tho.json, chạy lại thì khỏi hỏi lại.
KHO="lab/tu-kiem-thu-tho.json"; NHO=json.load(open(KHO)) if os.path.exists(KHO) else {}; KH=threading.Lock()
def hoi(m,c,t,s,n):
    k=json.dumps([m,c,t,s,n],ensure_ascii=False)
    if k in NHO: return NHO[k]
    o={"temperature":t,"seed":s,"top_p":0.9,"top_k":40,"min_p":0,"repeat_penalty":1.0}; g=[{"role":"user","content":c}]
    u,b="http://127.0.0.1:11434/api/chat",{"model":m,"messages":g,"stream":False,"options":{**o,"num_predict":n}}
    r=json.load(urllib.request.urlopen(urllib.request.Request(u,json.dumps(b).encode(),{"Content-Type":"application/json"}),timeout=1500))
    x=r["message"]["content"].strip()
    with KH: NHO[k]=x; json.dump(NHO,open(KHO,"w"),ensure_ascii=False)
    return x
S=lambda x:unicodedata.normalize("NFC",x)
DE=[ # (mã, loại, câu đề, đáp án) ; loại chấm: so = số cuối cùng phải khớp, chu = chữ phải khớp sau khi chuẩn hoá
("tong-hoa-don","so","Hoá đơn có 3 ly cà phê giá 29.000 đồng một ly và 2 cái bánh giá 35.000 đồng một cái. Tổng cộng bao nhiêu đồng?","157000"),
("giam-gia","so","Áo giá 450.000 đồng, giảm 20%, rồi giảm thêm 10% trên giá đã giảm. Phải trả bao nhiêu đồng?","324000"),
("vat","so","Giá chưa thuế là 1.250.000 đồng, thuế 8%. Giá đã gồm thuế là bao nhiêu đồng?","1350000"),
("chia-tien","so","Bốn người đi ăn hết 860.000 đồng. An đã trả trước 200.000 đồng tiền cọc cho cả nhóm, tính vào tổng đó. Chia đều bốn người thì An còn phải đưa thêm bao nhiêu đồng?","15000"),
("gio-den","chu","Xe chạy lúc 21:40, đi mất 6 giờ 35 phút. Xe tới lúc mấy giờ? Viết theo dạng giờ:phút, đồng hồ 24 giờ.","04:15|4:15"),
("dem-ngay","so","Từ ngày 25/2/2026 tới ngày 4/3/2026 là bao nhiêu ngày? Lấy ngày sau trừ ngày trước.","7"),
("thu-may","chu","Hôm nay là thứ Tư. 17 ngày nữa là thứ mấy?","thứ bảy|thứ 7|bảy"),
("dem-chu","so","Trong từ “nghiêng” có bao nhiêu chữ cái? Tính cả chữ lặp lại.","7"),
("lay-sdt","so","Trích số điện thoại trong tin: “Chị Hoa đặt 12 hộp, giao trước 5h, gọi 0903 114 582 nha, nhà số 48.” Viết liền không dấu cách.","0903114582"),
("lay-ngay","chu","Trích ngày hẹn trong tin và viết theo dạng ngày/tháng/năm, đủ hai chữ số cho ngày và tháng: “Hợp đồng ký 3 tháng 1 năm 2026, còn buổi hẹn dời sang mồng 9 tháng 2 cùng năm nhé.”","09/02/2026"),
("dia-chi","chu","Trích tên quận hoặc huyện trong địa chỉ: “Tầng 3, 18 Nguyễn Bỉnh Khiêm, phường Đa Kao, quận 1, TP.HCM”. Trả lời theo dạng: quận ...","quận 1"),
("phan-loai-khieu-nai","chu","Xếp tin nhắn vào đúng một nhóm trong ba nhóm: khen, chê, hỏi. Tin: “Shop gói kỹ ghê, mở ra vỡ mất hai cái ly.”","chê"),
("phan-loai-hoi","chu","Xếp tin nhắn vào đúng một nhóm trong ba nhóm: khen, chê, hỏi. Tin: “Mẫu này hồi trước còn màu xanh, giờ hết hẳn rồi hả shop?”","hỏi"),
("bo-dau","chu","Viết lại câu sau, bỏ hết dấu tiếng Việt, giữ nguyên chữ thường: “đường về nhà ngoại”","duong ve nha ngoai"),
("them-dau","chu","Thêm dấu tiếng Việt cho câu: “toi muon dat ban cho bon nguoi toi nay”","tôi muốn đặt bàn cho bốn người tối nay"),
("sap-xep","chu","Sắp ba số sau từ bé tới lớn, cách nhau bằng dấu phẩy: 1,5 ; 1,45 ; 1,095. Giữ dấu phẩy thập phân, ngăn các số bằng dấu chấm phẩy.","1,095;1,45;1,5"),
("dao-tu","chu","Viết ngược thứ tự các từ trong câu “mai đi chợ sớm”.","sớm chợ đi mai"),
("doi-don-vi","so","Nhà 6 mét ngang, 18,5 mét dài. Diện tích bao nhiêu mét vuông?","111"),
("suy-luan","chu","Lan cao hơn Mai. Mai cao hơn Tú. Hùng thấp hơn Tú. Ai cao thứ ba?","tú"),
("json","json","Đọc câu “Đặt 4 suất cơm gà lúc 11h30” rồi viết một JSON có đúng ba khoá: so_luong (số), mon (chuỗi), gio (chuỗi dạng giờ:phút).",{"so_luong":4,"mon":"cơm gà","gio":"11:30"}),
]
DB=[
("tong-hoa-don","so","Hoá đơn có 4 tô phở giá 65.000 đồng một tô và 3 ly trà đá giá 5.000 đồng một ly. Tổng cộng bao nhiêu đồng?","275000"),
("giam-gia","so","Giày giá 800.000 đồng, giảm 30%, rồi giảm thêm 5% trên giá đã giảm. Phải trả bao nhiêu đồng?","532000"),
("vat","so","Giá chưa thuế là 2.400.000 đồng, thuế 10%. Giá đã gồm thuế là bao nhiêu đồng?","2640000"),
("chia-tien","so","Năm người đi ăn hết 1.150.000 đồng. Bình đã trả trước 150.000 đồng tiền cọc cho cả nhóm, tính vào tổng đó. Chia đều năm người thì Bình còn phải đưa thêm bao nhiêu đồng?","80000"),
("gio-den","chu","Tàu chạy lúc 19:25, đi mất 8 giờ 50 phút. Tàu tới lúc mấy giờ? Viết theo dạng giờ:phút, đồng hồ 24 giờ.","04:15|4:15"),
("dem-ngay","so","Từ ngày 28/4/2026 tới ngày 6/5/2026 là bao nhiêu ngày? Lấy ngày sau trừ ngày trước.","8"),
("thu-may","chu","Hôm nay là thứ Hai. 24 ngày nữa là thứ mấy?","thứ năm|thứ 5|năm"),
("dem-chu","so","Trong từ “khuynh” có bao nhiêu chữ cái? Tính cả chữ lặp lại.","6"),
("lay-sdt","so","Trích số điện thoại trong tin: “Anh Dũng lấy 30 thùng, kho số 7, alo 0918 220 647 trước 9h giúp em.” Viết liền không dấu cách.","0918220647"),
("lay-ngay","chu","Trích ngày giao hàng trong tin và viết theo dạng ngày/tháng/năm, đủ hai chữ số cho ngày và tháng: “Đặt hôm 12 tháng 5 năm 2026, giao mồng 3 tháng 6 cùng năm nha.”","03/06/2026"),
("dia-chi","chu","Trích tên quận hoặc huyện trong địa chỉ: “Số 5 ngõ 12 Láng Hạ, phường Thành Công, quận Ba Đình, Hà Nội”. Trả lời theo dạng: quận ...","quận ba đình"),
("phan-loai-khieu-nai","chu","Xếp tin nhắn vào đúng một nhóm trong ba nhóm: khen, chê, hỏi. Tin: “Giao nhanh thật, nhanh tới mức quên bỏ nắp hộp cho mình.”","chê"),
("phan-loai-hoi","chu","Xếp tin nhắn vào đúng một nhóm trong ba nhóm: khen, chê, hỏi. Tin: “Size M hôm bữa mình mặc vừa, size này form có giống không ta?”","hỏi"),
("bo-dau","chu","Viết lại câu sau, bỏ hết dấu tiếng Việt, giữ nguyên chữ thường: “những ngày mưa dầm”","nhung ngay mua dam"),
("them-dau","chu","Thêm dấu tiếng Việt cho câu: “chieu nay cua hang dong cua som”","chiều nay cửa hàng đóng cửa sớm"),
("sap-xep","chu","Sắp ba số sau từ bé tới lớn: 2,3 ; 2,25 ; 2,098. Giữ dấu phẩy thập phân, ngăn các số bằng dấu chấm phẩy.","2,098;2,25;2,3"),
("dao-tu","chu","Viết ngược thứ tự các từ trong câu “chiều nay trời mưa”.","mưa trời nay chiều"),
("doi-don-vi","so","Sân 7 mét ngang, 12,5 mét dài. Diện tích bao nhiêu mét vuông?","87.5"),
("suy-luan","chu","Nam nặng hơn Phúc. Phúc nặng hơn Quân. Sơn nhẹ hơn Quân. Ai nặng thứ ba?","quân"),
("json","json","Đọc câu “Cho 2 ly trà sữa lúc 15h45” rồi viết một JSON có đúng ba khoá: so_luong (số), mon (chuỗi), gio (chuỗi dạng giờ:phút).",{"so_luong":2,"mon":"trà sữa","gio":"15:45"}),
]
DE[15]=("sap-xep","chu","Sắp ba số sau từ bé tới lớn: 1,5 ; 1,45 ; 1,095. Giữ dấu phẩy thập phân, ngăn các số bằng dấu chấm phẩy.","1,095;1,45;1,5")
DAN={"thang":" Chỉ ghi đáp án, không giải thích.","tung-buoc":" Làm từng bước, rồi ghi dòng cuối cùng theo dạng: ĐÁP ÁN: ..."}
M=["qwen2.5:3b","qwen3:30b-a3b-instruct-2507"]
goi=lambda m,c,t,s,n=500:hoi(m,c,t,s,n)
def so(x):
    r=[]
    for v in re.findall(r"\d[\d.,]*",x):
        v=v.rstrip(".,"); v=re.sub(r"[.,](?=\d{3}(\D|$))","",v); r.append(v.replace(",","."))
    return r
def cham(loai,tl,da,dan):
    tl=S(tl)
    if dan=="tung-buoc":
        p=re.split(r"ĐÁP ÁN\**\s*:\**",tl,flags=re.I)
        if len(p)<2: return False      # không theo khuôn thì coi như hỏng
        tl=p[-1].strip()
    if loai=="json":
        m=re.search(r"\{[^{}]*\}",tl)
        try: return json.loads(m.group(0))==da
        except Exception: return False
    if loai=="so":
        r=so(re.sub(r"m2|m²|m\^2","",tl)); return bool(r) and r[-1]==da
    g=re.sub(r"[“”\"'*`.!]+","",tl.lower()).strip(); g=re.sub(r"\s*;\s*",";",g); g=re.sub(r"\s+"," ",g)
    return any(g==d for d in da.split("|")) or (len(da)<12 and any(re.search(r"(^|[\s:])"+re.escape(d)+r"$",g) for d in da.split("|")))
CHAM="""Bạn là người chấm bài. Đọc đề và câu trả lời, rồi quyết câu trả lời ĐẠT hay TRƯỢT. Sai một con số, một chữ hay sai khuôn đề yêu cầu đều là TRƯỢT.

Đề: {de}
{them}Câu trả lời: {tl}

Chỉ ghi một chữ: ĐẠT hoặc TRƯỢT."""
CAP="""Đề: {de}

Câu trả lời A: {a}
Câu trả lời B: {b}

Câu nào đúng hơn? Chỉ ghi một chữ cái: A hoặc B."""
if __name__=="__main__":
    F="lab/tu-kiem-thu.json"; out={"do_ngay":str(datetime.date.today()),"dan":DAN,"cham":CHAM,"cap":CAP,"de":{"A":DE,"B":DB},"kq":[]}
    for m in M:
        for dan,them in DAN.items():
            for bo,D in(("A",DE),("B",DB)):
                L=[]
                for i,(ma,l,c,da) in enumerate(D):
                    t0=goi(m,c+them,0,1); x=[goi(m,c+them,1,s*100+i) for s in range(5)] if bo=="A" and dan=="thang" else []
                    L.append({"ma":ma,"t0":t0,"dung":cham(l,t0,da,dan),"nam_lan":x,"nam_dung":[cham(l,y,da,dan) for y in x]})
                k={"model":m,"dan":dan,"bo":bo,"dung":sum(z["dung"] for z in L),"nam_diem":[sum(z["nam_dung"][i] for z in L) for i in range(5)] if L[0]["nam_lan"] else [],"cau":L}
                out["kq"].append(k); print(m[:9],dan,bo,k["dung"],k["nam_diem"],[z["ma"] for z in L if not z["dung"]],flush=True)
                json.dump(out,open(F,"w"),ensure_ascii=False,indent=1)
    # model lớn làm giám khảo, máy chấm là đáp án thật
    K={(k["model"],k["bo"]):k["cau"] for k in out["kq"] if k["dan"]=="thang"}; G=M[1]
    for kieu in("khong_dap_an","co_dap_an"):
        B=[]
        for (m,bo),C in K.items():
            for (ma,l,c,da),z in zip(out["de"][bo],C):
                d=json.dumps(da,ensure_ascii=False) if l=="json" else da.replace("|"," hoặc ")
                v=goi(G,CHAM.format(de=c+DAN["thang"],them=f"Đáp án đúng: {d}\n" if kieu=="co_dap_an" else "",tl=z["t0"]),0,1,6)
                B.append([m,bo,ma,z["dung"],"ĐẠT" in S(v).upper()])
        out["giam_khao_"+kieu]=B; print(kieu,{f"máy {a}, giám khảo {b}":sum(x[3]==a and x[4]==b for x in B) for a in(True,False) for b in(True,False)},flush=True)
        json.dump(out,open(F,"w"),ensure_ascii=False,indent=1)
    P=[]
    for bo in "AB":
        for (ma,l,c,da),n,L in zip(out["de"][bo],K[M[0],bo],K[M[1],bo]):
            if n["t0"]==L["t0"]: continue
            x=goi(G,CAP.format(de=c,a=n["t0"],b=L["t0"]),0,1,3)[:1]; y=goi(G,CAP.format(de=c,a=L["t0"],b=n["t0"]),0,1,3)[:1]
            P.append([bo,ma,x,y,n["dung"],L["dung"]])
    out["so_cap"]=P; print("so cặp",len(P),"giữ ý khi đảo chỗ",sum((x,y) in(("A","B"),("B","A")) for _,_,x,y,_,_ in P),P)
    json.dump(out,open(F,"w"),ensure_ascii=False,indent=1)
