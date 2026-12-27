"""Bài agent-viet-code. Vòng viết, chạy thử, sửa: model viết hàm cộng doanh thu ngày của tiệm bánh, máy chạy bộ kiểm hiện, gửi lỗi lại, tối đa 5 vòng. Bộ kiểm giấu (10 ca) không bao giờ đưa cho model.
Code của model chạy trong sandbox-exec: cấm mạng, cấm ghi file, 5 giây. Chạy: python3 lab/agent-viet-code.py -> lab/agent-viet-code.json"""
import json, re, subprocess, sys, urllib.request, datetime, tempfile, os
import os; CUA = os.environ.get("OLLAMA_CUA", "http://localhost:11434")
M = ["qwen2.5:3b", "qwen3:30b-a3b-instruct-2507"]
HIEN = [("DH-1;2;85000;;xong", 170000), ("DH-1;2;85000;;xong\nDH-2;1;60000;10%;xong", 224000), ("DH-1;2;85000;;xong\nDH-2;3;45000;;huỷ", 170000), ("", 0)]
THEM = [("DH-1;2;85.000;;xong", 170000), ("DH-1;1;1,250,000;;xong", 1250000)]  # hai cách ghi tiền có thật trong file, chỉ báo cho model ở cách thứ hai
GIAU = [("DH-1;3;45.000;;xong", 135000), ("DH-1;1;1.250.000;;xong", 1250000), ("DH-1;2;1,250,000;;xong", 2500000), ("DH-1;1;85.000;10%;xong", 76500), ("DH-1;1;60.000;;Xong\nDH-2;1;60.000;;Huỷ", 60000), ("DH-1;1;60000;;xong\n\nDH-2;1;60000;;xong\n", 120000),
 (" DH-1 ; 2 ; 60000 ; ; xong ", 120000), ("DH-1;2;60000;15 %;xong", 102000), ("DH-1;1;85000đ;;xong", 85000), ("DH-1;10;85000;100%;xong", 0)]
def de(ca): return """Viết hàm Python doanh_thu(van_ban) cộng doanh thu trong ngày từ file đơn hàng của một tiệm bánh.
Mỗi dòng là một đơn, năm ô cách nhau bằng dấu chấm phẩy: mã đơn;số lượng;đơn giá;giảm giá;trạng thái.
Tiền một đơn = số lượng × đơn giá, trừ phần trăm giảm giá nếu có. Bỏ qua đơn có trạng thái huỷ. Trả về số đồng, kiểu int.
Các ca phải đúng:
""" + "\n".join(f"doanh_thu({a!r}) == {b}" for a, b in ca) + "\nChỉ dùng thư viện chuẩn. Chỉ trả về một khối code."
CAM = "(version 1)(allow default)(deny network*)(deny file-write*)"
def thu(code, ca):
    t = code + "\nimport json as _j\n_r=[]\nfor _a,_b in _j.loads(" + repr(json.dumps(ca)) + "):\n    try: _x=doanh_thu(_a); _r.append([_a,_b,_x if isinstance(_x,(int,float,str,type(None))) else str(_x),_x==_b])\n    except Exception as _e: _r.append([_a,_b,type(_e).__name__+': '+str(_e)[:80],False])\nprint('KQ'+_j.dumps(_r))"
    try: p = subprocess.run(["sandbox-exec", "-p", CAM, sys.executable, "-B", "-c", t], capture_output=True, text=True, timeout=5)
    except subprocess.TimeoutExpired: return None, "quá 5 giây"
    k = [l for l in p.stdout.split("\n") if l.startswith("KQ")]
    return (json.loads(k[-1][2:]), None) if k else (None, (p.stderr.strip().split("\n") or ["?"])[-1][:200])
def goi(m, ms, s): 
    r = json.load(urllib.request.urlopen(urllib.request.Request(CUA + "/api/chat", json.dumps({"model": m, "messages": ms, "stream": False, "options": {"temperature": .7, "seed": s, "num_predict": 1000}}).encode()), timeout=1800)); return r["message"]["content"]
def lay(x): k = re.findall(r"```(?:python)?\n(.*?)```", x, re.S); return k[0] if k else x
out = {"do_ngay": str(datetime.date.today()), "de_it": de(HIEN), "de_du": de(HIEN + THEM), "giau": GIAU, "kq": {}}
if os.path.exists("lab/agent-viet-code.json"): out.update({k: v for k, v in json.load(open("lab/agent-viet-code.json")).items() if k in ("kq",)})  # chạy tiếp phần còn thiếu
for m in M:
    for ten, ca in (("it_bai_kiem", HIEN), ("du_bai_kiem", HIEN + THEM)):
        L = out["kq"].setdefault(m + "|" + ten, [])
        for s in range(len(L), 10):
            ms = [{"role": "user", "content": de(ca)}]; V = []
            for v in range(5):
                x = goi(m, ms, s); c = lay(x); r, loi = thu(c, ca); g, lg = thu(c, GIAU); h = sum(a[3] for a in r) if r else 0
                V.append({"code": c, "hien": h, "giau": sum(a[3] for a in g) if g else 0, "loi": loi, "ct_hien": r, "ct_giau": g})
                if h == len(ca): break
                p = loi or "\n".join(f"doanh_thu({a!r}) phải ra {b}, hàm của bạn ra {k}" for a, b, k, ok in r if not ok)
                ms += [{"role": "assistant", "content": x}, {"role": "user", "content": "Chạy thử thấy sai:\n" + p + "\nSửa lại. Chỉ trả về một khối code đầy đủ."}]
            L.append(V); json.dump(out, open("lab/agent-viet-code.json", "w"), ensure_ascii=False, indent=1); print(m, ten, s, [(v["hien"], v["giau"], v["loi"]) for v in V], flush=True)
        out["kq"][m + "|" + ten] = L; json.dump(out, open("lab/agent-viet-code.json", "w"), ensure_ascii=False, indent=1)
