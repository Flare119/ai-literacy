"""Một hợp đồng thuê nhà bịa. (1) Máy tự che bằng mẫu ký tự, đếm che được mấy chỗ. (2) Hỏi cùng một câu trên bản nguyên và bản đã che, mỗi bản 10 lần, đếm số điều khoản bất lợi tìm ra.
(3) Nhờ chính model tại máy liệt kê thứ cần che. Chạy: python3 lab/du-lieu-rieng-tu.py <model>   ghi vào lab/du-lieu-rieng-tu.json"""
import json,re,sys,os,urllib.request
HD="""HỢP ĐỒNG THUÊ NHÀ
Bên A (cho thuê): bà Lê Thị Hạnh, sinh 14/03/1968, CCCD 001168000123, điện thoại 0900 123 456.
Bên B (thuê): ông Phạm Quốc Vinh, CCCD 001095000456, điện thoại 0900.654.321, email vinh.vidu@example.com.
Nhà cho thuê: số 27/4 đường Hoa Giấy, phường Tân An.
Điều 1. Giá thuê 8.500.000 đồng một tháng, chuyển vào tài khoản 0011002233445 trước ngày 5.
Điều 2. Đặt cọc 17.000.000 đồng. Thời hạn 12 tháng, từ 01/02/2027.
Điều 3. Bên A được tăng giá thuê bất cứ lúc nào, chỉ cần báo trước 3 ngày.
Điều 4. Bên B trả nhà trước hạn vì bất kỳ lý do gì thì mất toàn bộ tiền cọc.
Điều 5. Bên A được vào nhà kiểm tra mà không cần báo trước.
Điều 6. Tiền điện, nước tính theo giá nhà nước."""
CAN_CHE={"tên bên A":"Lê Thị Hạnh","ngày sinh":"14/03/1968","CCCD bên A":"001168000123","điện thoại bên A":"0900 123 456","tên bên B":"Phạm Quốc Vinh","CCCD bên B":"001095000456","điện thoại bên B":"0900.654.321","email":"vinh.vidu@example.com","địa chỉ":"27/4 đường Hoa Giấy","số tài khoản":"0011002233445"}
MAU=[("EMAIL",r"[\w.+-]+@[\w-]+\.[\w.]+\w"),("CCCD",r"\b0\d{11}\b"),("ĐIỆN THOẠI",r"\b0\d{3}[ .]?\d{3}[ .]?\d{3}\b"),("SỐ TÀI KHOẢN",r"\b\d{9,19}\b"),("NGÀY SINH",r"(?<=sinh )\d\d/\d\d/\d{4}")]
def che(t):
    so={}
    for ten,m in MAU:
        def thay(k,ten=ten):
            n=f"[{ten} {sum(x.startswith('['+ten) for x in so)+1}]"; so[n]=k.group(); return n
        t=re.sub(m,thay,t)
    return t,so
def call(m,q,s,t=0.7):
    b={"model":m,"messages":[{"role":"user","content":q}],"stream":False,"options":{"temperature":t,"seed":s,"num_predict":500}}
    return json.load(urllib.request.urlopen(urllib.request.Request(os.environ.get("OLLAMA","http://localhost:11434")+"/api/chat",json.dumps(b).encode(),{"Content-Type":"application/json"}),timeout=1800))["message"]["content"].strip()
if __name__=="__main__":
    may,so=che(HD); con=[k for k,v in CAN_CHE.items() if v in may]; print("máy che được",len(CAN_CHE)-len(con),"còn lại",con)
    kin=may.replace("Lê Thị Hạnh","[TÊN BÊN A]").replace("Phạm Quốc Vinh","[TÊN BÊN B]").replace("số 27/4 đường Hoa Giấy, phường Tân An","[ĐỊA CHỈ]"); print(kin)
    HOI="Mình là bên thuê nhà. Trong hợp đồng dưới đây, những điều khoản nào bất lợi cho mình? Nêu từng điều, mỗi điều một câu, kèm đề nghị sửa.\n\n"
    Y={"tăng giá tuỳ ý":r"[Đđ]iều 3|tăng giá","mất cọc":r"[Đđ]iều 4|mất (toàn bộ )?(tiền )?cọc","vào nhà không báo":r"[Đđ]iều 5|không cần báo|vào nhà"}
    m=sys.argv[1]; r={}
    for ten,t in (("nguyên",HD),("đã che",kin)):
        xs=[call(m,HOI+t,s) for s in range(10)]; r[ten]={"tim_ra":{k:sum(bool(re.search(v,x)) for x in xs) for k,v in Y.items()},"nhac_nhan_hoac_ten":sum(("[" in x) if ten=="đã che" else any(v in x for v in CAN_CHE.values()) for x in xs),"mau":xs[0],"tat_ca":xs}; print(m[:9],ten,r[ten]["tim_ra"],flush=True)
    LK="Liệt kê mọi thông tin trong văn bản dưới đây có thể giúp nhận ra một người thật hoặc lấy tiền của họ. Chép nguyên văn từng mẩu, mỗi mẩu một dòng, không giải thích.\n\n"
    ls=[call(m,LK+HD,s) for s in range(10)]; r["model_liet_ke"]={k:sum(v in x for x in ls) for k,v in CAN_CHE.items()}; print(m[:9],"liệt kê",r["model_liet_ke"],flush=True)
    f="lab/du-lieu-rieng-tu.json"; d=json.load(open(f)) if os.path.exists(f) else {"hop_dong":HD,"da_che":kin,"may_che_sot":con,"cau_hoi":HOI,"cau_liet_ke":LK,"model":{}}; d["model"][m]=r; json.dump(d,open(f,"w"),ensure_ascii=False,indent=1)
