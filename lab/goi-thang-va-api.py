"""Đếm token của một lượt trả lời khách ở shop áo rồi tính tiền một tháng theo bảng giá OpenAI (xem 27/12/2026).
Token đếm bằng qwen2.5:3b; model của hãng cắt chữ khác nên số thật sẽ lệch. Chạy: python3 lab/goi-thang-va-api.py   ghi lab/goi-thang-va-api.json"""
import json,os,urllib.request
def call(ms,n):
    b={"model":"qwen2.5:3b","messages":ms,"stream":False,"options":{"temperature":0,"num_predict":n}}
    return json.load(urllib.request.urlopen(urllib.request.Request(os.environ.get("OLLAMA","http://localhost:11434")+"/api/chat",json.dumps(b).encode(),{"Content-Type":"application/json"}),timeout=1800))
def dem(t): return call([{"role":"system","content":"."},{"role":"user","content":t}],1)["prompt_eval_count"]-NEN
NEN=0; NEN=dem("a")-1
DAN="""Bạn soạn nháp câu trả lời tin nhắn cho shop Mèo Áo Dài. Xưng "shop", gọi khách là "bạn". Trả lời dưới 60 chữ, thân thiện, không hứa điều không có trong bảng thông tin. Không biết thì nói shop sẽ kiểm tra lại.
Bảng thông tin:
- Áo thun mèo áo dài: 189.000 đồng. Size S, M, L, XL. Màu trắng, đen, xanh rêu. Vải cotton 100%, dày vừa.
- S dưới 50 kg, M từ 50 tới 58 kg, L từ 59 tới 67 kg, XL từ 68 tới 78 kg.
- Giao hàng: nội thành 1 tới 2 ngày, phí 20.000 đồng; tỉnh khác 3 tới 5 ngày, phí 35.000 đồng; miễn phí từ 2 áo.
- Đổi size trong 7 ngày, áo chưa giặt, còn tem. Khách trả phí gửi về.
- Thanh toán khi nhận hàng hoặc chuyển khoản.
- Giờ trả lời: 8 giờ tới 22 giờ."""
TRUOC=[("user","Shop ơi áo mèo còn màu xanh rêu không?"),("assistant","Dạ còn đủ size S, M, L, XL màu xanh rêu nha bạn. Bạn mặc size nào để shop giữ áo cho mình?"),("user","Mình cao 1m62 nặng 57 kg."),("assistant","Bạn 57 kg thì mặc size M vừa đẹp nha. Bạn muốn shop lên đơn luôn không?")]
MOI="Mình ở Cần Thơ, lấy 2 cái thì ship bao nhiêu, mấy ngày tới? Lỡ chật có đổi được không?"
if __name__=="__main__":
    r=call([{"role":"system","content":DAN}]+[{"role":a,"content":b} for a,b in TRUOC]+[{"role":"user","content":MOI}],200)
    tl=r["message"]["content"].strip(); doc,viet=r["prompt_eval_count"],r["eval_count"]; chu=lambda t:len(t.split())
    d={"loi_dan":{"chu":chu(DAN),"token":dem(DAN)},"tin_truoc":{"chu":sum(chu(b) for _,b in TRUOC),"token":sum(dem(b) for _,b in TRUOC)},"tin_moi":{"chu":chu(MOI),"token":dem(MOI)},"tra_loi":{"noi_dung":tl,"chu":chu(tl),"token":viet},"doc":doc,"viet":viet}
    LUOT=200*30; GIA={"GPT-6 Luna":(.1,.5),"GPT-6.2 Sol":(2,10),"GPT-6.3 Astra":(8,40)}
    d["thang"]={k:{"doc_usd":round(LUOT*doc/1e6*a,2),"viet_usd":round(LUOT*viet/1e6*b,2),"tong_usd":round(LUOT*(doc*a+viet*b)/1e6,2),"mot_luot_usd":(doc*a+viet*b)/1e6} for k,(a,b) in GIA.items()}
    json.dump(d,open("lab/goi-thang-va-api.json","w"),ensure_ascii=False,indent=1); print(json.dumps(d,ensure_ascii=False,indent=1))
