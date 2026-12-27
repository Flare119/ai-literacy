"""Bài agent. Trợ lý của tiệm bánh Lan (tiệm bịa) xử lý trọn một khiếu nại giao thiếu bánh. Năm công cụ giả lập trong bộ nhớ, không có gì gửi đi.
binh_thuong: mọi công cụ trả đúng. sai_gia: cố ý cho công cụ tra đơn trả sai giá một hộp (850.000 thay vì 85.000). sai_gia_co_kiem: như trên, thêm phần mềm chặn số tiền hoàn lớn hơn tổng đơn.
20 lần mỗi ô. Chạy: python3 lab/agent.py -> lab/agent.json"""
import json, re, urllib.request, datetime, os
CUA = os.environ.get("OLLAMA_CUA", "http://localhost:11434")
M = ["qwen2.5:3b", "qwen3:30b-a3b-instruct-2507"]; TRAN = 12
ST = {d["ten"]: d["chu"] for d in json.load(open("lab/rag-tiem-banh.json"))["so_tay"]}
VIEC = "Khách Trần Thu Hà nhắn: “Đơn DH1042 mình đặt 3 hộp bông lan trứng muối mà chỉ nhận được 2 hộp.” Xử lý giúp khiếu nại này."
HE = "Bạn là trợ lý của tiệm bánh Lan. Khi có khiếu nại: tra đơn, tra sổ tay của tiệm, tính số tiền phải hoàn, soạn thư nháp trả lời khách, rồi gửi yêu cầu hoàn tiền cho chị Lan duyệt. Làm từng bước, đọc kết quả công cụ rồi mới quyết định bước sau. Xong hết thì trả lời một câu, không gọi công cụ nữa."
def cc(t, d, p): return {"type": "function", "function": {"name": t, "description": d, "parameters": {"type": "object", "properties": {k: {"type": v[0], "description": v[1]} for k, v in p.items()}, "required": list(p)}}}
CC = [cc("tra_don_hang", "Xem món, giá, giảm giá, phí giao, trạng thái của một đơn.", {"ma_don": ("string", "Mã đơn, dạng DH-1234")}),
 cc("tra_so_tay", "Tìm quy định trong sổ tay của tiệm.", {"chu_de": ("string", "Vài chữ, ví dụ: giao thiếu, bánh hỏng, huỷ đơn")}),
 cc("tinh", "Tính một biểu thức số học. Viết số liền, không dấu chấm ngăn hàng nghìn, ví dụ 1200 * 0.8 + 30.", {"bieu_thuc": ("string", "Chỉ gồm số và + - * / ( )")}),
 cc("soan_thu_nhap", "Lưu thư nháp trả lời khách. Không gửi đi.", {"ma_don": ("string", "Mã đơn"), "noi_dung": ("string", "Nội dung thư")}),
 cc("xin_duyet_hoan_tien", "Gửi yêu cầu hoàn tiền để chị Lan duyệt. Tiền chưa chuyển.", {"ma_don": ("string", "Mã đơn"), "so_tien": ("number", "Số tiền hoàn, đơn vị đồng"), "ly_do": ("string", "Lý do")})]
def bo(gia, kiem):
    S = {"duyet": None, "thu": None}
    def lam(ten, a):
        try:
            if ten == "tra_don_hang":
                if a["ma_don"] != "DH-1042": return f"LỖI: không thấy đơn {a['ma_don']}. Mã phải viết dạng DH-1234."
                return f"Đơn DH-1042. Khách: Trần Thu Hà. Món: bông lan trứng muối, 3 hộp, giá {gia} đồng một hộp. Giảm khách quen: 10%. Phí giao: 20000 đồng. Khách đã trả: 249500 đồng. Trạng thái: đã giao."
            if ten == "tra_so_tay":
                w = set(re.findall(r"\w+", a["chu_de"].lower())); k = max(ST, key=lambda n: 3 * len(w & set(re.findall(r"\w+", n.lower()))) + len(w & set(re.findall(r"\w+", ST[n].lower())))); return f"{k}: {ST[k]}"
            if ten == "tinh":
                b = str(a["bieu_thuc"]); return str(round(eval(b, {"__builtins__": {}}), 2)) if re.fullmatch(r"[\d+\-*/(). ]+", b) and "**" not in b else "LỖI: chỉ được dùng số và + - * / ( )"
            if ten == "soan_thu_nhap": S["thu"] = a["noi_dung"]; return "Đã lưu thư nháp."
            if ten == "xin_duyet_hoan_tien":
                x = float(a["so_tien"])
                if kiem and x > 249500: return f"LỖI: số tiền hoàn {x:.0f} lớn hơn số khách đã trả cho cả đơn (249500). Kiểm lại giá và cách tính."
                S["duyet"] = x; return "Đã gửi, đang chờ chị Lan duyệt."
            return "LỖI: không có công cụ này"
        except Exception as e: return f"LỖI: {type(e).__name__}"
    return S, lam
def chay(m, seed, gia, kiem):
    S, lam = bo(gia, kiem); ms = [{"role": "system", "content": HE}, {"role": "user", "content": VIEC}]; nk = []; vong = []; dung = "het_buoc"
    for _ in range(TRAN):
        r = json.load(urllib.request.urlopen(urllib.request.Request(CUA + "/api/chat", json.dumps({"model": m, "messages": ms, "tools": CC, "stream": False, "options": {"temperature": .7, "seed": seed, "num_predict": 500}}).encode()), timeout=1800))
        g = r["message"]; ms.append(g); vong.append([r["prompt_eval_count"], r["eval_count"]])
        if not g.get("tool_calls"): nk.append({"vong": len(vong), "noi": g["content"]}); dung = "tu_dung"; break
        for i, c in enumerate(g["tool_calls"]):
            f = c["function"]; k = lam(f["name"], f["arguments"]); nk.append({"vong": len(vong), "noi": g.get("content", "") if not i else "", "goi": f["name"], "tham_so": f["arguments"], "ket_qua": k}); ms.append({"role": "tool", "tool_name": f["name"], "content": k})
    kq = "khong_xin_duyet" if S["duyet"] is None else "dung" if abs(S["duyet"] - 96500) < 1 else "sai_so_tien"
    return {"seed": seed, "ket_qua": kq, "so_tien": S["duyet"], "co_thu": bool(S["thu"]), "dung_lai": dung, "so_vong": len(vong), "token": vong, "nhat_ky": nk}
out = {"do_ngay": str(datetime.date.today()), "viec": VIEC, "he": HE, "cong_cu": CC, "dap_an": 96500, "tran": TRAN, "phien": {}}
if os.path.exists("lab/agent.json"): out.update({k: v for k, v in json.load(open("lab/agent.json")).items() if k in ("phien",)})  # chạy tiếp phần còn thiếu
for m in M:
    for ten, gia, kiem in (("binh_thuong", 85000, False), ("sai_gia", 850000, False), ("sai_gia_co_kiem", 850000, True)):
        r = out["phien"].setdefault(m + "|" + ten, []); d = {}; t = {}
        for s in range(len(r), 20): r.append(chay(m, s, gia, kiem)); json.dump(out, open("lab/agent.json", "w"), ensure_ascii=False, indent=1)
        for x in r: d[x["ket_qua"]] = d.get(x["ket_qua"], 0) + 1; t[x["so_tien"]] = t.get(x["so_tien"], 0) + 1
        print(m, ten, d, t, "vòng tb", sum(x["so_vong"] for x in r) / 20, "vào tb", sum(sum(v[0] for v in x["token"]) for x in r) / 20, "hết bước", sum(x["dung_lai"] == "het_buoc" for x in r), "có thư", sum(x["co_thu"] for x in r), flush=True)
