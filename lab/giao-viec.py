"""So ba cách ra lệnh trên cùng 40 tin nhắn khách của một tiệm bánh. Temperature 0, mỗi tin một lần.
Nhãn đúng do người viết bài gán theo định nghĩa trong lời dặn B, gán trước khi chạy. Lời dặn viết một lần, không sửa sau khi xem kết quả.
A2 là A thêm câu bắt chỉ ghi tên nhóm, để tách phần do cách ghi với phần do thiếu định nghĩa.
Lưu dần sau mỗi tin, chạy lại thì làm tiếp phần còn thiếu.
Chạy: python3 lab/giao-viec.py"""
import json, urllib.request, datetime, pathlib, unicodedata
from math import comb
D = pathlib.Path(__file__).with_suffix('.json')
T = [l.split('|', 1) for l in """gấp|Chị ơi bánh em đặt lấy chiều nay cho em thêm dòng chữ Mừng thọ bà nhé
gấp|Bên mình giao tới đâu rồi ạ, 3 giờ tiệc bắt đầu rồi
gấp|Bé nhà mình ăn bánh hồi sáng xong nổi mẩn đỏ khắp người, trong bánh có đậu phộng không
gấp|Mai mình cần 30 bánh su cho lớp con, còn làm kịp không shop
gấp|Đơn sáng mai của Hạnh đổi địa chỉ sang 12 Lê Lợi giúp mình
gấp|Mình tới tiệm lấy bánh mà cửa đóng, gọi không ai nghe
gấp|Tối nay cho mình huỷ cái bánh kem dâu nha, nhà có việc
gấp|Bánh giao trưa nay bị móp một góc, 5 giờ là cúng rồi, đổi giúp mình được không
gấp|Ngày mai 8h anh qua lấy bánh, em nhớ xuất hoá đơn công ty cho anh
gấp|Cả nhà ăn bánh bông lan hôm qua xong đau bụng hết, shop xem lại giúp
gấp|Còn bánh mì nguyên cám không shop, mình ghé trong một tiếng nữa
gấp|Shipper bảo không tìm ra nhà mình, đang đứng ở đầu hẻm 45
gấp|Sáng mai sinh nhật sếp mà giờ mới nhớ, nhận bánh 20cm không em
gấp|Bánh cưới giao trưa mai nhớ để lạnh giúp chị, trời nóng lắm
thường|Cần gấp báo giá 200 phần teabreak cho hội thảo tháng sau
thường|Shop có dạy làm bánh không ạ
thường|Mình muốn đặt bánh sinh nhật cho thứ bảy tuần sau, có mẫu khủng long không
thường|Tuần trước mình bị tính dư 20 nghìn tiền ship, shop kiểm lại giúp
thường|Bánh để tủ lạnh được mấy ngày vậy em
thường|Tiệm mở cửa mấy giờ, chủ nhật có bán không
thường|Cho xin bảng giá bánh trung thu đi ạ
thường|Nhanh nhanh trả lời giúp chị, bánh 25cm bao nhiêu tiền để chị tính cho đám giỗ cuối tháng
thường|Bên em có bánh cho người ăn chay không
thường|Mình đặt cọc hôm trước cho bánh ngày 20 tháng sau, giờ đổi vị cam sang vị chanh được không
thường|Tiệm có chi nhánh ở Thủ Đức chưa
thường|Bánh lần trước hơi ngọt, lần sau đặt giảm đường được không
thường|Mua 10 hộp cookie có bớt không shop
thường|Công ty anh muốn ký hợp đồng cung cấp bánh hằng tháng, liên hệ ai
bỏ qua|GẤP!!! Vay vốn lãi suất 0 phần trăm, giải ngân trong ngày, liên hệ ngay
bỏ qua|Cảm ơn shop nha, bánh ngon lắm
bỏ qua|Ok em
bỏ qua|Con đón em chưa, mẹ nấu cơm rồi nha
bỏ qua|Bên em chuyên chạy quảng cáo Facebook, tăng 300 phần trăm đơn, anh chị quan tâm nhắn em
bỏ qua|Chúc shop cuối tuần vui vẻ
bỏ qua|Trúng thưởng xe SH, bấm vào đường dẫn này để nhận trong hôm nay
bỏ qua|Xin lỗi mình nhắn nhầm số
bỏ qua|Đã nhận được bánh rồi nhé, cảm ơn em
bỏ qua|Cần sang gấp mặt bằng quận 3 trong hôm nay, giá rẻ
bỏ qua|Hihi đẹp quá
bỏ qua|Tuyển cộng tác viên làm tại nhà, thu nhập 500 nghìn một ngày, nhắn ngay""".split('\n')]
A = "Phân loại tin nhắn này là gấp, thường hay bỏ qua."
B = """Bạn giúp một tiệm bánh nhỏ xếp tin nhắn của khách, để chủ tiệm biết trả lời tin nào trước.
Xếp vào đúng một trong ba nhóm:
- gấp: đơn phải giao hoặc lấy hôm nay hay ngày mai, hoặc có người bị dị ứng, đau bụng sau khi ăn bánh.
- thường: khách hỏi giá, hỏi thông tin, góp ý, hoặc đặt bánh cho ngày xa hơn ngày mai, dù họ giục trả lời nhanh.
- bỏ qua: quảng cáo, lừa đảo, nhắn nhầm, lời cảm ơn hay chào hỏi không cần trả lời, dù trong tin có chữ gấp.
Chỉ ghi tên nhóm: gấp, thường hoặc bỏ qua."""
C = B + """

Ví dụ:
Tin nhắn: Chiều nay 4h em qua lấy bánh nha
Nhóm: gấp
Tin nhắn: Trả lời gấp giúp mình, tháng sau đặt 50 bánh thì giá sao
Nhóm: thường
Tin nhắn: Thanh lý gấp tủ bánh cũ, ai mua liên hệ trong hôm nay
Nhóm: bỏ qua"""
A2 = "Phân loại tin nhắn này là gấp, thường hay bỏ qua. Chỉ ghi tên nhóm: gấp, thường hoặc bỏ qua."
CACH = {"A": A, "A2": A2, "B": B, "C": C}; M = ["qwen2.5:3b", "qwen3:30b-a3b-instruct-2507"]
def goi(m, q):
    b = {"model": m, "messages": [{"role": "user", "content": q}], "stream": False, "options": {"top_k": 40, "top_p": 0.9, "repeat_penalty": 1.0, "temperature": 0, "seed": 0, "num_predict": 200}}
    return json.load(urllib.request.urlopen(urllib.request.Request("http://localhost:11434/api/chat", json.dumps(b).encode(), {"Content-Type": "application/json"}), timeout=300))["message"]["content"].strip()
def nhan(x):
    """Nhãn xuất hiện sớm nhất trong câu trả lời; không có thì để trống."""
    x = unicodedata.normalize("NFC", x).lower(); v = [(x.find(n), n) for n in ("gấp", "thường", "bỏ qua") if n in x]
    return min(v)[1] if v else ""
def mcnemar(b, c):
    n = b + c; return 1.0 if not n else min(1.0, 2 * sum(comb(n, i) for i in range(min(b, c) + 1)) / 2 ** n)
if __name__ == "__main__":
    out = {"do_ngay": str(datetime.date.today()), "cai_dat": "top_k 40, top_p 0,9, không phạt lặp, temperature 0, seed 0, mỗi tin một lần", "cach": CACH, "ket_qua": json.load(open(D))["ket_qua"] if D.exists() else []}
    co = {(r["model"], r["tin"]) for r in out["ket_qua"]}
    for m in M:
        for i, (dg, tin) in enumerate(T):
            if (m, tin) in co: continue
            r = {"model": m, "tin": tin, "dung": dg}
            for k, p in CACH.items(): x = goi(m, p + "\n\nTin nhắn: " + tin + ("\nNhóm:" if k == "C" else "")); r[k] = nhan(x); r[k + "_raw"] = x
            out["ket_qua"].append(r); json.dump(out, open(D, "w"), ensure_ascii=False, indent=1)
    json.dump(out, open(D, "w"), ensure_ascii=False, indent=1)
    for m in M:
        R = [r for r in out["ket_qua"] if r["model"] == m]; print(m, {k: sum(r[k] == r["dung"] for r in R) for k in CACH}, "trống", {k: sum(r[k] == "" for r in R) for k in CACH})
        for x, y in ("AB", "BC", "AC"):
            b = sum(r[x] == r["dung"] != r[y] for r in R); c = sum(r[y] == r["dung"] != r[x] for r in R); print("  ", x, y, "chỉ", x, "đúng", b, "chỉ", y, "đúng", c, "p", round(mcnemar(b, c), 4))
        for k in CACH: print("  ", k, [(r["dung"], r[k], r["tin"][:45]) for r in R if r[k] != r["dung"]])
