"""Bài api. Gọi thật tới Ollama tại máy: một lời gọi đủ dòng, trả lời theo dòng, tính không nhớ, mã lỗi.
Chạy: python3 lab/api.py  -> lab/api.json"""
import json, time, urllib.request, urllib.error, datetime, statistics as st
G = __import__("os").environ.get("OLLAMA_CUA", "http://localhost:11434")
def goi(duong, than):
    yc = urllib.request.Request(G + duong, json.dumps(than).encode(), {"Content-Type": "application/json"})
    try:
        r = urllib.request.urlopen(yc, timeout=200); return r.status, dict(r.headers), r.read().decode()
    except urllib.error.HTTPError as e: return e.code, dict(e.headers), e.read().decode()
out = {"do_ngay": str(datetime.date.today())}
than = {"model": "qwen2.5:3b", "messages": [{"role": "system", "content": "Bạn là trợ lý của tiệm bánh Lan. Trả lời khách trong một câu."},
        {"role": "user", "content": "Bánh bông lan trứng muối để được mấy ngày?"}], "temperature": 0, "seed": 1, "max_tokens": 60}
s, h, b = goi("/v1/chat/completions", than); out["mot_loi_goi"] = {"gui": than, "ma": s, "dau": h, "nhan": json.loads(b)}
# không nhớ: lượt hai gửi riêng và gửi kèm lượt một
A = {"role": "user", "content": "Tôi tên là Hạnh, tôi dị ứng đậu phộng."}; Q = {"role": "user", "content": "Tôi tên gì và dị ứng món gì? Nếu không biết thì nói không biết."}
R = {"role": "assistant", "content": "Vâng, tôi ghi nhận."}
out["nho"] = {}
for m in ["qwen2.5:3b", "qwen3:30b-a3b-instruct-2507"]:
    for ten, ms in [("gui_rieng", [Q]), ("gui_kem", [A, R, Q])]:
        x = [json.loads(goi("/v1/chat/completions", {"model": m, "messages": ms, "temperature": 1, "seed": i, "max_tokens": 60})[2]) for i in range(10)]
        out["nho"][m + "|" + ten] = {"token_vao": x[0]["usage"]["prompt_tokens"], "lan": [y["choices"][0]["message"]["content"] for y in x]}
# lỗi
out["loi"] = {}
for ten, d, t in [("sai_ten_model", "/v1/chat/completions", {"model": "khong-co-model-nay", "messages": [Q]}), ("thieu_messages", "/v1/chat/completions", {"model": "qwen2.5:3b"})]:
    s, _, b = goi(d, t); out["loi"][ten] = [s, b]
json.dump(out, open("lab/api.json", "w"), ensure_ascii=False, indent=1)
print(json.dumps(out, ensure_ascii=False, indent=1)[:9000])
