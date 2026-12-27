"""Cùng một lời gọi, 50 lần: thời gian trả lời rải ra sao? Hai kiểu: để model viết tự do, và chặn đúng 20 token.
Cần Ollama ở cổng 11434 và qwen2.5:3b. Chạy: python3 van-hanh.py"""
import json, os, statistics as st, time, urllib.request, datetime
CAU = "Tóm tắt bản tin sau cho người đi làm buổi sáng: Sáng nay mưa lớn làm ngập ba tuyến đường ở quận 7. Xe buýt số 34 tạm đổi lộ trình tới hết ngày. Trường học vẫn mở cửa bình thường."
def goi(s, tran):
    b = {"model": "qwen2.5:3b", "stream": False, "messages": [{"role": "user", "content": CAU}], "options": {"num_predict": tran, "temperature": 1, "seed": s}}
    t = time.perf_counter(); d = json.load(urllib.request.urlopen(urllib.request.Request("http://localhost:11434/api/chat", json.dumps(b).encode(), {"Content-Type": "application/json"}), timeout=250))
    return {"giay": round(time.perf_counter() - t, 3), "token": d["eval_count"], "nap_ms": round(d["load_duration"] / 1e6)}
pv = lambda x, p: sorted(x)[max(0, -(-len(x) * p // 100) - 1)]
O = {"do_ngay": datetime.datetime.now().isoformat(timespec="minutes"), "cau_lenh": CAU, "n": 50, "tai_may": os.getloadavg(), "luot_dau": goi(999, 20)}
print("lượt đầu", O["luot_dau"]); X = {"tu_do": [], "chan_20": []}
for s in range(50): X["tu_do"].append(goi(s, 400)); X["chan_20"].append(goi(s, 20))
for k, z in X.items():
    t = [a["giay"] for a in z]; O[k] = {"trung_binh": round(st.mean(t), 2), "p50": pv(t, 50), "p95": pv(t, 95), "nhanh_nhat": min(t), "cham_nhat": max(t), "token_it": min(a["token"] for a in z), "token_nhieu": max(a["token"] for a in z), "lan": z}
    print(k, {a: b for a, b in O[k].items() if a != "lan"})
json.dump(O, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "van-hanh.json"), "w"), ensure_ascii=False, indent=1)
