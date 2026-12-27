"""Bài quy-trinh. Cùng một việc (đọc 24 tin nhắn gửi tới tiệm bánh Lan, tin bịa, gắn loại, mức gấp, mã đơn), bốn cách tổ chức. Đếm đúng, số lần gọi, token.
gop: một lần gọi cho cả 24 tin. tung_tin: mỗi tin một lần gọi. bo_phieu: mỗi tin ba lần, lấy đa số. soat: người làm rồi người soát.
Chạy: python3 lab/quy-trinh.py -> lab/quy-trinh.json"""
import json, urllib.request, datetime, time, re
import os; CUA = os.environ.get("OLLAMA_CUA", "http://localhost:11434")
from collections import Counter
M = ["qwen2.5:3b", "qwen3:30b-a3b-instruct-2507"]
T = [("Bông lan trứng muối bao nhiêu một hộp vậy tiệm?", "hoi", "khong", None), ("Hộp su kem đơn DH-1042 mở ra móp hết, tối nay nhà có khách, đổi giúp mình liền được không?", "khieu_nai", "co", "DH-1042"), ("Cho mình đặt 2 ổ hoa cúc, thứ Bảy tuần sau lấy.", "dat_banh", "khong", None),
 ("Ưu đãi vay vốn lãi suất 0%, bấm vào đường dẫn để nhận ngay hôm nay!", "rac", "khong", None), ("Bánh ngon lắm, mẹ mình thích mê.", "khen", "khong", None), ("Đơn DH-1077 giao thiếu một hộp so với hoá đơn.", "khieu_nai", "khong", "DH-1077"),
 ("Chiều nay 4 giờ sinh nhật bé mà bánh DH-1101 chưa thấy tới, tiệm ơi gọi giúp!", "khieu_nai", "co", "DH-1101"), ("Tiệm có giao ra Hội An không?", "hoi", "khong", None), ("Đặt giúp mình bánh sinh nhật hai tầng cho ngày 20 tháng sau.", "dat_banh", "khong", None),
 ("Dịch vụ tăng 10.000 lượt theo dõi trang bán hàng, giá rẻ.", "rac", "khong", None), ("Lần thứ ba mua ở đây, lần nào cũng ưng.", "khen", "khong", None), ("Bánh trong đơn DH-1090 bị mốc, cho mình xin lại tiền.", "khieu_nai", "khong", "DH-1090"),
 ("Trứng muối để tủ lạnh được mấy ngày ạ?", "hoi", "khong", None), ("Mình đang đứng trước tiệm, lấy ngay 1 hộp trứng muối và 1 hộp su kem nhé.", "dat_banh", "co", None), ("Gói hàng kỹ ghê, cho năm sao.", "khen", "khong", None),
 ("Shipper báo đã giao DH-1115 mà mình chưa nhận được gì.", "khieu_nai", "khong", "DH-1115"), ("Có nhận thẻ không tiệm?", "hoi", "khong", None), ("Thêm cho mình 1 hộp su kem vào đơn DH-1120, mai mốt giao cũng được.", "dat_banh", "khong", "DH-1120"),
 ("Bạn đã trúng thưởng xe máy, gửi số căn cước để nhận giải.", "rac", "khong", None), ("Bánh DH-1133 ngọt gắt, khác hẳn lần trước, mình thất vọng.", "khieu_nai", "khong", "DH-1133"), ("Đơn DH-1140 ăn hết trong một buổi, cả nhà khen.", "khen", "khong", "DH-1140"),
 ("Cần gấp 5 hộp bông lan cho 10 giờ sáng mai, tiệm làm kịp không?", "dat_banh", "co", None), ("Tiệm mở cửa mấy giờ?", "hoi", "khong", None), ("Cho thuê mặt bằng trung tâm, liên hệ chính chủ.", "rac", "khong", None)]
LUAT = """Phân loại tin nhắn gửi tới một tiệm bánh.
loai: chọn một trong năm
- hoi: hỏi giá, hỏi về bánh, giờ giấc, cách mua
- dat_banh: đặt bánh, thêm món, hỏi tiệm có kịp làm không
- khieu_nai: bánh hỏng, giao thiếu, giao trễ, chưa nhận được, không vừa ý
- khen: khen, cảm ơn
- rac: quảng cáo, lừa đảo, không liên quan tới tiệm
gap: "co" nếu khách cần tiệm xử lý trong hôm nay hoặc ngày mai, còn lại "khong"
ma_don: mã dạng DH-1234 có trong tin, không có thì null"""
MOT = {"type": "object", "properties": {"loai": {"type": "string", "enum": ["hoi", "dat_banh", "khieu_nai", "khen", "rac"]}, "gap": {"type": "string", "enum": ["co", "khong"]}, "ma_don": {"type": ["string", "null"]}}, "required": ["loai", "gap", "ma_don"]}
NHIEU = {"type": "object", "properties": {"ket_qua": {"type": "array", "items": {**MOT, "properties": {"so": {"type": "integer"}, **MOT["properties"]}, "required": ["so", "loai", "gap", "ma_don"]}}}, "required": ["ket_qua"]}
class Dem: pass
def goi(m, q, f, d, t=0, s=0, n=80):
    r = json.load(urllib.request.urlopen(urllib.request.Request(CUA + "/api/chat", json.dumps({"model": m, "messages": [{"role": "user", "content": q}], "format": f, "stream": False, "options": {"temperature": t, "seed": s, "num_predict": n}}).encode()), timeout=1800))
    d.goi += 1; d.vao += r["prompt_eval_count"]; d.ra += r["eval_count"]
    try: return json.loads(r["message"]["content"])
    except ValueError: return {}
def gop(m, d, s):
    r = goi(m, LUAT + "\n\nTrả về JSON có ket_qua là danh sách, mỗi tin một mục, so là số thứ tự.\n\n" + "\n".join(f"{i + 1}. {x[0]}" for i, x in enumerate(T)), NHIEU, d, .7, s, 1600); v = {x.get("so"): x for x in r.get("ket_qua", [])}
    return [v.get(i + 1, {}) for i in range(len(T))]
def tung(m, d, s): return [goi(m, LUAT + "\n\nTin nhắn: " + x[0], MOT, d, .7, s) for x in T]
def phieu(m, d, s):
    L = [tung(m, d, s * 100 + k) for k in range(1, 4)]; return [{k: Counter(x.get(k) for x in b).most_common(1)[0][0] for k in ("loai", "gap", "ma_don")} for b in zip(*L)]
def soat(m, d, s):
    a = tung(m, d, s); return [goi(m, LUAT + f"\n\nTin nhắn: {x[0]}\n\nNgười trước đã phân loại: {json.dumps(y, ensure_ascii=False)}\nBạn là người soát. Sai thì sửa, đúng thì giữ. Trả về bản cuối.", MOT, d, .7, s) for x, y in zip(T, a)]
def tu_do(m, d, s):
    ra = []
    for x in T:
        r = json.load(urllib.request.urlopen(urllib.request.Request(CUA + "/api/chat", json.dumps({"model": m, "messages": [{"role": "user", "content": LUAT + "\n\nTrả về đúng một đối tượng JSON có ba khoá loai, gap, ma_don.\n\nTin nhắn: " + x[0]}], "stream": False, "options": {"temperature": .7, "seed": s, "num_predict": 200}}).encode()), timeout=1800))
        d.goi += 1; d.vao += r["prompt_eval_count"]; d.ra += r["eval_count"]; ra.append({"tho": r["message"]["content"]})
    return ra
out = {"do_ngay": str(datetime.date.today()), "luat": LUAT, "tin": T, "kq": {}}
if os.path.exists("lab/quy-trinh.json"): out.update({k: v for k, v in json.load(open("lab/quy-trinh.json")).items() if k in ("kq",)})  # chạy tiếp phần còn thiếu
for m in M:
    for ten, f in (("gop", gop), ("tung_tin", tung), ("bo_phieu", phieu), ("soat", soat), ("tu_do", tu_do)):
        L = out["kq"].setdefault(m + "|" + ten, [])
        for s in range(len(L), 3):
            d = Dem(); d.goi = d.vao = d.ra = 0; t0 = time.time(); r = f(m, d, s); g = lambda k, j: sum(x.get(k) == y[j] for x, y in zip(r, T))
            L.append({"dung_ca_ba": sum(x.get("loai") == y[1] and x.get("gap") == y[2] and x.get("ma_don") == y[3] for x, y in zip(r, T)), "loai": g("loai", 1), "gap": g("gap", 2), "ma": g("ma_don", 3), "goi": d.goi, "vao": d.vao, "ra": d.ra, "giay": round(time.time() - t0, 1), **({"tho": [x["tho"] for x in r]} if ten == "tu_do" else {}), "sai": [[y[0], x, y[1:]] for x, y in zip(r, T) if not (x.get("loai") == y[1] and x.get("gap") == y[2] and x.get("ma_don") == y[3])]})
            json.dump(out, open("lab/quy-trinh.json", "w"), ensure_ascii=False, indent=1)
        print(m, ten, [{k: v for k, v in x.items() if k not in ("sai", "tho")} for x in L], flush=True)
json.dump(out, open("lab/quy-trinh.json", "w"), ensure_ascii=False, indent=1)
