"""Bộ nhớ đệm phần đầu: gửi cùng một tài liệu dài, đổi chỗ khác nhau, model phải đọc lại bao nhiêu token?
Cần Ollama ở cổng 11434 và qwen2.5:3b. Chạy: python3 chi-phi.py"""
import json, os, statistics as st, urllib.request, datetime
def goi(c):
    b = {"model": "qwen2.5:3b", "stream": False, "messages": [{"role": "user", "content": c}], "options": {"num_predict": 8, "temperature": 0}}
    d = json.load(urllib.request.urlopen(urllib.request.Request("http://localhost:11434/api/chat", json.dumps(b).encode(), {"Content-Type": "application/json"}), timeout=250))
    return {k: v for k, v in d.items() if k.startswith("prompt_eval")}
R = {k: [] for k in ("lan_dau", "doi_cau_hoi_o_cuoi", "doi_gio_o_dau", "doi_gio_o_cuoi")}
for v in range(10):
    TL = f"Nội quy kho số {v*37+11}.\n" + "\n".join(f"Điều {i}. Hàng loại {i} nhập trước {6+i%12} giờ, để ở kệ {i*7%50}, người giữ kho ký sổ rồi mới được xuất." for i in range(1, 71))
    A = lambda gio, q: f"Bây giờ là {gio}.\n{TL}\n\nCâu hỏi: {q}"
    B = lambda gio, q: f"{TL}\n\nBây giờ là {gio}. Câu hỏi: {q}"
    g = f"{v+8}:0"; q5, q9 = "Hàng loại 5 để ở kệ nào?", "Hàng loại 9 nhập trước mấy giờ?"
    for k, c in (("lan_dau", A(g + "0", q5)), ("doi_cau_hoi_o_cuoi", A(g + "0", q9)), ("doi_gio_o_dau", A(g + "1", q9)), (None, B(g + "1", q9)), ("doi_gio_o_cuoi", B(g + "2", q9))):
        t = goi(c)
        if k: R[k].append({"tong": t["prompt_eval_count"], "dem": t.get("prompt_eval_cached_count"), "ms": round(t.get("prompt_eval_duration", 0) / 1e6, 1)})
K = {k: {"tong": st.median(x["tong"] for x in z), "dem": st.median(x["dem"] or 0 for x in z), "ms": st.median(x["ms"] for x in z), "ms_thap": min(x["ms"] for x in z), "ms_cao": max(x["ms"] for x in z)} for k, z in R.items()}
for k, z in K.items(): print(k, z)
print(R["lan_dau"][0], os.getloadavg())
json.dump({"do_ngay": datetime.datetime.now().isoformat(timespec="minutes"), "n": 10, "kq": K, "lan": R}, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "chi-phi.json"), "w"), ensure_ascii=False, indent=1)
