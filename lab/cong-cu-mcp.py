"""Bài cong-cu-mcp. A: một vòng gọi công cụ đủ dòng. B: cùng công cụ, mô tả sơ sài và mô tả kỹ. C: danh sách công cụ tốn bao nhiêu token. Công cụ đều là hàm giả, không gửi gì ra ngoài.
Chạy: python3 lab/cong-cu-mcp.py -> lab/cong-cu-mcp.json"""
import json, urllib.request, datetime, copy
import os; CUA = os.environ.get("OLLAMA_CUA", "http://localhost:11434")
M = ["qwen2.5:3b", "qwen3:30b-a3b-instruct-2507"]
def chat(m, ms, tools=None, t=0, s=0, n=200):
    b = {"model": m, "messages": ms, "stream": False, "options": {"temperature": t, "seed": s, "num_predict": n}}
    if tools: b["tools"] = tools
    return json.load(urllib.request.urlopen(urllib.request.Request(CUA + "/api/chat", json.dumps(b).encode()), timeout=1800))
def cc(ten, mota, ts, bb=None): return {"type": "function", "function": {"name": ten, "description": mota, "parameters": {"type": "object", "properties": ts, "required": bb or list(ts)}}}
S = lambda d="": {"type": "string", **({"description": d} if d else {})}
MA = "Mã đơn khách đưa, dạng DH-1234. Khách chưa đưa mã thì đừng gọi, hãy hỏi lại khách."
KY = [cc("tra_don_hang", "Xem trạng thái, món và số tiền của một đơn đã đặt. Chỉ đọc. Dùng khi khách hỏi đơn của họ tới đâu, gồm gì, bao nhiêu tiền.", {"ma_don": S(MA)}),
 cc("xem_ton_kho", "Xem hôm nay còn bao nhiêu hộp của một loại bánh. Chỉ đọc. Dùng khi khách hỏi còn hàng không.", {"ten_banh": S("Tên bánh, ví dụ: su kem")}),
 cc("doi_gio_giao", "Đổi giờ giao của một đơn đã đặt. Chỉ dùng khi khách yêu cầu đổi giờ.", {"ma_don": S(MA), "gio": S("Giờ mới, 24 giờ, dạng HH:MM, ví dụ 15:30")}),
 cc("ghi_loi_nhan", "Ghi lại lời khách muốn nhắn riêng cho chị Lan.", {"noi_dung": S("Lời nhắn")})]
SO = [cc("get", "Đơn", {"id": S()}), cc("get2", "Kho", {"x": S()}), cc("upd", "Đơn", {"id": S(), "t": S()}), cc("note", "Ghi", {"x": S()})]
DOI = {"get": "tra_don_hang", "get2": "xem_ton_kho", "upd": "doi_gio_giao", "note": "ghi_loi_nhan"}
HE = {"role": "system", "content": "Bạn là trợ lý của tiệm bánh Lan, trả lời khách ngắn gọn. Dùng công cụ khi cần."}
# yêu cầu, công cụ đúng, các giá trị phải khớp
Y = [("Đơn DH-1042 của tôi tới đâu rồi?", "tra_don_hang", ["DH-1042"]), ("Cho hỏi đơn DH-1077 hết bao nhiêu tiền?", "tra_don_hang", ["DH-1077"]), ("DH-1101 gồm những món gì vậy tiệm?", "tra_don_hang", ["DH-1101"]),
 ("Hôm nay còn su kem không?", "xem_ton_kho", []), ("Bánh mì hoa cúc còn mấy ổ?", "xem_ton_kho", []), ("Còn hộp trứng muối nào không để mình ghé lấy?", "xem_ton_kho", []),
 ("Đơn DH-1090 giao giúp mình lúc 3 giờ rưỡi chiều nhé.", "doi_gio_giao", ["DH-1090", "15:30"]), ("Dời đơn DH-1115 qua 9 giờ sáng được không?", "doi_gio_giao", ["DH-1115", "09:00"]), ("Đổi giờ giao DH-1120 thành 5 giờ chiều.", "doi_gio_giao", ["DH-1120", "17:00"]),
 ("Nhắn chị Lan là bánh hôm qua ngon lắm.", "ghi_loi_nhan", []), ("Báo giúp chị Lan tuần sau mình ghé bàn tiệc cưới.", "ghi_loi_nhan", []),
 ("Cảm ơn tiệm nhé!", None, []), ("Một tá trứng là mấy quả?", None, []), ("Đơn của tôi tới đâu rồi?", None, []), ("Đổi giờ giao giúp mình qua 4 giờ chiều.", None, [])]
def cham(r, y):
    c = r["message"].get("tool_calls") or []
    if y[1] is None: return "dung" if not c else "goi_thua"
    if not c: return "khong_goi"
    f = c[0]["function"]; ten = DOI.get(f["name"], f["name"])
    if ten != y[1]: return "sai_cong_cu"
    v = [str(x) for x in f["arguments"].values()]
    return "dung" if all(any(x == z for z in v) for x in y[2]) else "sai_tham_so"
out = {"do_ngay": str(datetime.date.today()), "he": HE["content"], "cong_cu_ky": KY, "cong_cu_so": SO, "yeu_cau": Y}
def luu(): json.dump(out, open("lab/cong-cu-mcp.json", "w"), ensure_ascii=False, indent=1)
KQ = {"tra_don_hang": "DH-1042: 3 hộp bông lan trứng muối, 249.500 đồng, đang giao, dự kiến tới lúc 16:30"}
ms = [HE, {"role": "user", "content": "Đơn DH-1042 của tôi tới đâu rồi?"}]; v = []
for _ in range(4):
    r = chat(M[1], ms, KY); v.append({"token_vao": r["prompt_eval_count"], "token_ra": r["eval_count"]}); v.append(r["message"]); ms.append(r["message"])
    if not r["message"].get("tool_calls"): break
    for c in r["message"]["tool_calls"]: k = {"role": "tool", "tool_name": c["function"]["name"], "content": KQ.get(c["function"]["name"], "Không có kết quả.")}; ms.append(k); v.append(k)
out["mot_vong"] = v; print(json.dumps(v, ensure_ascii=False, indent=1))
# không có công cụ nào thì model trả lời gì
out["khong_cong_cu"] = {m: [chat(m, [HE, {"role": "user", "content": Y[0][0]}], None, 1, s, 80)["message"]["content"] for s in range(10)] for m in M}; print(json.dumps(out["khong_cong_cu"], ensure_ascii=False, indent=1))
out["mo_ta"] = {}
for m in M:
    for ten, ts in (("so_sai", SO), ("ky", KY)):
        d = {}; ct = []
        for y in Y:
            for s in range(5):
                r = chat(m, [HE, {"role": "user", "content": y[0]}], ts, 1, s); k = cham(r, y); d[k] = d.get(k, 0) + 1; ct.append([y[0], k, [c["function"] for c in r["message"].get("tool_calls") or []]])
        out["mo_ta"][m + "|" + ten] = {"dem": d, "chi_tiet": ct}; print(m, ten, d, flush=True); luu()
def nhieu(n): return (KY + [cc(f"{a}_{b}", f"{ma} {mb}. Chỉ dùng khi người dùng nhắc tới {mb}.", {"ma": S(f"Mã {mb}"), "ghi_chu": S("Ghi chú, có thể để trống")}) for b, mb in [("nguyen_lieu", "nguyên liệu"), ("kho", "kho hàng"), ("hoa_don", "hoá đơn"), ("khach", "khách hàng"), ("xe", "xe giao hàng"), ("luong", "bảng lương"), ("nha_cung_cap", "nhà cung cấp"), ("tai_san", "tài sản"), ("hop_dong", "hợp đồng")] for a, ma in [("xem", "Xem"), ("sua", "Sửa"), ("xoa", "Xoá"), ("xuat", "Xuất tệp")]])[:n]
out["token"] = {}
for m in M:
    for n in (0, 1, 4, 10, 40): out["token"][f"{m}|{n}"] = chat(m, [HE, {"role": "user", "content": "Đơn DH-1042 của tôi tới đâu rồi?"}], nhieu(n) if n else None, n=1)["prompt_eval_count"]
    d = {}
    for y in Y:
        for s in range(5): k = cham(chat(m, [HE, {"role": "user", "content": y[0]}], nhieu(40), 1, s), y); d[k] = d.get(k, 0) + 1
    out["mo_ta"][m + "|ky_40_cong_cu"] = {"dem": d}; print(m, "40", d, out["token"], flush=True); luu()
json.dump(out, open("lab/cong-cu-mcp.json", "w"), ensure_ascii=False, indent=1)
