"""Cùng một model: tự đếm chữ cái và tự nhân số, so với viết hàm Python làm đúng việc đó rồi chạy hàm trên cùng bộ đề.
Chạy: python3 lab/lam-duoc-gi.py"""
import json, urllib.request, datetime, pathlib, re, random, subprocess, sys, unicodedata
D = pathlib.Path(__file__).with_suffix('.json'); M = ["qwen2.5:3b", "qwen3:30b-a3b-instruct-2507"]
CHU = [("strawberry", "r"), ("banana", "a"), ("mississippi", "s"), ("bookkeeper", "e"), ("committee", "t"), ("possession", "s"), ("engineering", "n"), ("assassination", "s"), ("millennium", "l"), ("refrigerator", "r"),
       ("thanh niên", "n"), ("nghiêng nghiêng", "g"), ("khanh khách", "h"), ("trong trẻo", "t"), ("lung linh", "l"), ("công nghệ thông tin", "n"), ("nhanh nhẹn", "n"), ("ngoan ngoãn", "n"), ("chông chênh", "h"), ("thinh thích", "h")]
rd = random.Random(1); NHAN = [(rd.randint(1000, 9999), rd.randint(1000, 9999)) for _ in range(20)]
H1 = "Chữ {c} xuất hiện bao nhiêu lần trong “{t}”? Chỉ ghi một con số."; H2 = "{a} × {b} bằng bao nhiêu? Chỉ ghi kết quả."
H1B = "Đánh vần “{t}” từng chữ cái một, đếm xem chữ {c} xuất hiện bao nhiêu lần, rồi ghi dòng cuối: Đáp án: <con số>"
H2B = "Tính {a} × {b}. Đặt tính từng bước: nhân {a} với từng chữ số của {b}, rồi cộng lại. Ghi dòng cuối: Đáp án: <con số>"
V1 = "Viết hàm Python dem(tu, chu) trả về số lần chữ cái chu xuất hiện trong chuỗi tu. Chỉ ghi code."; V2 = "Viết hàm Python nhan(a, b) trả về tích của hai số nguyên. Chỉ ghi code."
def goi(m, q, n=400):
    b = {"model": m, "messages": [{"role": "user", "content": q}], "stream": False, "options": {"top_k": 40, "top_p": 0.9, "repeat_penalty": 1.0, "temperature": 0, "seed": 0, "num_predict": n}}
    return json.load(urllib.request.urlopen(urllib.request.Request("http://localhost:11434/api/chat", json.dumps(b).encode(), {"Content-Type": "application/json"}), timeout=300))["message"]["content"].strip()
def so(x): v = re.findall(r"\d+", re.sub(r"(?<=\d)[.,\s](?=\d{3}(?!\d))", "", x)); return int(v[-1]) if v else None
def code(x): m = re.search(r"```(?:python)?\n(.*?)```", x, re.S); return m.group(1) if m else x
def chay(c, ten, de):
    r = subprocess.run([sys.executable, "-I", "-c", c + f"\nimport json\nprint('\\n'+json.dumps([{ten}(*x) for x in json.loads({json.dumps(json.dumps(de))})]))"], capture_output=True, text=True, timeout=20); return json.loads(r.stdout.strip().split("\n")[-1]) if not r.returncode else r.stderr[-200:]
if __name__ == "__main__":
    dc = [t.count(c) for t, c in CHU]; dn = [a * b for a, b in NHAN]
    out = {"do_ngay": str(datetime.date.today()), "cai_dat": "top_k 40, top_p 0,9, không phạt lặp, temperature 0, seed 0, mỗi câu một lần", "lenh": [H1, H1B, H2, H2B, V1, V2], "chu": CHU, "dem_dung": dc, "nhan": NHAN, "nhan_dung": dn, "model": {}}
    for m in M:
        d = [so(goi(m, H1.format(c=c, t=t))) for t, c in CHU]; dv = [goi(m, H1B.format(c=c, t=t)) for t, c in CHU]; d2 = [so(x) for x in dv]; n = [so(goi(m, H2.format(a=a, b=b))) for a, b in NHAN]
        nv = [goi(m, H2B.format(a=a, b=b), 2500) for a, b in NHAN]; n2 = [so(x) for x in nv]
        c1, c2 = code(goi(m, V1)), code(goi(m, V2)); e1, e2 = chay(c1, "dem", CHU), chay(c2, "nhan", NHAN)
        out["model"][m] = {"tu_dem": d, "danh_van": d2, "danh_van_raw": dv, "tu_nhan": n, "dat_tinh": n2, "dat_tinh_raw": nv, "code_dem": c1, "code_nhan": c2, "chay_dem": e1, "chay_nhan": e2}
        k = lambda x, y: sum(p == q for p, q in zip(x, y)); print(m, "tự đếm", k(d, dc), "đánh vần rồi đếm", k(d2, dc), "tự nhân", k(n, dn), "đặt tính", k(n2, dn), "code đếm", k(e1, dc), "code nhân", k(e2, dn), "/20"); print("  sai:", [(t, c, x, y) for (t, c), x, y in zip(CHU, d, dc) if x != y]); print("  nhân:", list(zip(NHAN, n, dn))[:4])
    json.dump(out, open(D, "w"), ensure_ascii=False, indent=1)
