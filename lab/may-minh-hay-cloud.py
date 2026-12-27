"""Nhiều người hỏi một máy cùng lúc. Cần Ollama ở cổng 11434, model qwen2.5:3b và qwen3:30b-a3b-instruct-2507.
A. 1, 2, 4, 8 yêu cầu cùng lúc: chờ bao lâu tới chữ đầu, mỗi người nhận chữ nhanh cỡ nào, cả máy viết được bao nhiêu.
B. Model 30 tỷ tham số: tốc độ viết và công suất cả máy (chỉ trên MacBook, đọc từ ioreg).
C. Vì sao gom lô có lợi: nhân một ma trận to với 1, 2, 4, 8, 16 vector một lượt.
Chạy: python3 may-minh-hay-cloud.py [A|B|C ...]"""
import json, os, re, statistics as st, subprocess, sys, threading, time, urllib.request, datetime
from concurrent.futures import ThreadPoolExecutor
RA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "may-minh-hay-cloud.json")
KQ = json.load(open(RA)) if os.path.exists(RA) else {}
def luu(k, v):
    KQ[k] = v; json.dump(KQ, open(RA, "w"), ensure_ascii=False, indent=1)
CAU = "Kể một câu chuyện dài về chuyến xe đêm số {} từ Đà Lạt về Sài Gòn."
def goi(model, cau, n, seed, t0=None):
    t0 = t0 or time.perf_counter(); dau = None
    b = {"model": model, "stream": True, "messages": [{"role": "user", "content": cau}], "options": {"num_predict": n, "temperature": 0.8, "seed": seed}}
    r = urllib.request.urlopen(urllib.request.Request("http://localhost:11434/api/chat", json.dumps(b).encode(), {"Content-Type": "application/json"}), timeout=280)
    for l in r:
        d = json.loads(l)
        if dau is None and d.get("message", {}).get("content"): dau = time.perf_counter() - t0
    return {"chu_dau": round(dau, 3), "xong": round(time.perf_counter() - t0, 3), "token": d["eval_count"], "viet_tok_s": round(d["eval_count"] / d["eval_duration"] * 1e9, 1),
            "doc_token": d["prompt_eval_count"], "doc_ms": round(d.get("prompt_eval_duration", 0) / 1e6, 1)}
def A():
    goi("qwen2.5:3b", "Chào bạn.", 5, 0)
    R = {n: [] for n in (1, 2, 4, 8)}
    for v in range(5):
        for n in R:
            t0 = time.perf_counter()
            with ThreadPoolExecutor(n) as e: x = list(e.map(lambda i: goi("qwen2.5:3b", CAU.format(v * 100 + n * 10 + i), 100, i, t0), range(n)))
            R[n].append(sorted(x, key=lambda a: a["chu_dau"]))
    tom = [{"so_nguoi": n, "chu_dau_nguoi_dau": st.median(z[0]["chu_dau"] for z in R[n]), "chu_dau_nguoi_cuoi": st.median(z[-1]["chu_dau"] for z in R[n]),
            "moi_nguoi_tok_s": st.median(a["viet_tok_s"] for z in R[n] for a in z), "ca_may_tok_s": round(st.median(sum(a["token"] for a in z) / max(a["xong"] for a in z) for z in R[n]), 1)} for n in R]
    for t in tom: print(t)
    print("8 người, vòng 1:", [a["chu_dau"] for a in R[8][0]])
    luu("A", {"cau_lenh": CAU, "vong": 5, "tom": tom, "lan": R, "tai_may": os.getloadavg()})
def cong_suat():
    s = subprocess.run(["ioreg", "-rn", "AppleSmartBattery"], capture_output=True, text=True).stdout
    g = lambda k: (lambda m: int(m[1]) / 1000 if m else None)(re.search(r'"%s"=(\d+)' % k, s))
    return g("SystemLoad"), g("SystemPowerIn")
def B():
    def lay(giay):
        x = []; t = time.time()
        while time.time() - t < giay: x.append(cong_suat()); time.sleep(3)
        return x
    M = "qwen3:30b-a3b-instruct-2507"; goi(M, "Chào bạn.", 5, 0)
    ranh = lay(75); ket = []; dung = [False]; ban = []
    def doc():
        while not dung[0]: ban.append(cong_suat()); time.sleep(3)
    th = threading.Thread(target=doc); th.start(); t = time.time(); i = 0
    while time.time() - t < 150: ket.append(goi(M, CAU.format(i), 800, i)); i += 1
    dung[0] = True; th.join()
    r = {"ranh_W": ranh, "ban_W": ban, "lan": ket, "viet_tok_s": st.median(a["viet_tok_s"] for a in ket)}
    for k in ("ranh_W", "ban_W"): print(k, r[k])
    print(r["viet_tok_s"], len(ket)); luu("B", r)
def C():
    import numpy as np
    W = np.random.default_rng(0).standard_normal((16384, 16384), dtype=np.float32); ra = []
    for n in (1, 2, 4, 8, 16):
        x = np.random.default_rng(1).standard_normal((16384, n), dtype=np.float32); t = []
        for _ in range(15): a = time.perf_counter(); W @ x; t.append(time.perf_counter() - a)
        m = st.median(t) * 1000; ra.append({"so_vector": n, "ms": round(m, 1), "ms_moi_vector": round(m / n, 2)}); print(ra[-1])
    luu("C", ra)
KQ["luc"] = datetime.datetime.now().isoformat(timespec="minutes")
for k in sys.argv[1:] or ["A", "B", "C"]: {"A": A, "B": B, "C": C}[k]()
