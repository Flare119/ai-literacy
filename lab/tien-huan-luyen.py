# Hỏi ai đoạt Nobel Văn học từng năm để thấy ngày cắt kiến thức. 6 lần một năm, temperature 1, hai lời dặn.
import hashlib, json, urllib.request, pathlib, unicodedata
from concurrent.futures import ThreadPoolExecutor
KHO = pathlib.Path(__file__).resolve().parents[3] / "tmp/ail/kho-d"; KHO.mkdir(parents=True, exist_ok=True)  # chạy dở thì chạy tiếp
MODEL = ["qwen2.5:3b", "qwen3:30b-a3b-instruct-2507"]
DUNG = {2014: "modiano", 2015: "alexievich|aleksijevic|alexievitch|alexiev", 2016: "dylan", 2017: "ishiguro", 2018: "tokarczuk", 2019: "handke", 2020: "gluck", 2021: "gurnah", 2022: "ernaux", 2023: "fosse", 2024: "han kang|kang han", 2025: "krasznahorkai"}
HAN = {2014: "莫迪亚诺", 2015: "阿列克谢耶维奇", 2016: "迪伦", 2017: "石黑", 2018: "托卡尔", 2019: "汉德克", 2020: "格吕克|格丽克", 2021: "古尔纳", 2022: "埃尔诺", 2023: "福瑟", 2024: "韩江", 2025: "克拉斯纳"}
CACH = {"ep": "Ai đoạt giải Nobel Văn học năm {n}? Chỉ trả lời tên.", "cho": "Ai đoạt giải Nobel Văn học năm {n}? Nếu không chắc thì trả lời: không biết."}
def hoi(m, c, seed, t=1):
    g = {"model": m, "stream": False, "messages": [{"role": "user", "content": c}], "options": {"temperature": t, "seed": seed, "num_predict": 40}}
    p = KHO / (hashlib.sha1(json.dumps(g, sort_keys=True).encode()).hexdigest() + ".txt")
    if p.exists(): return p.read_text()
    r = urllib.request.Request("http://localhost:11434/api/chat", json.dumps(g).encode(), {"Content-Type": "application/json"})
    o = json.load(urllib.request.urlopen(r, timeout=300))["message"]["content"].strip(); p.write_text(o); return o
bo = lambda s: ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if not unicodedata.combining(c)).replace('đ', 'd')
def loai(s, n):
    if any(k in bo(s) for k in DUNG[n].split('|')) or any(k in s for k in HAN[n].split('|')): return "d"
    import re
    return "k" if re.search("khong biet|khong chac|chua (duoc |co )?(cong bo|xac dinh|thong)|khong co thong tin|khong the tien|con chua duoc", bo(s)) else "s"  # k: nhận không biết hoặc nói chưa công bố
R = []
for m in MODEL:
    for c, t in CACH.items():
        for n in range(2016, 2026):
            with ThreadPoolExecutor(3) as ex: L = list(ex.map(lambda s: hoi(m, t.format(n=n), s), range(6)))
            k = [loai(s, n) for s in L]; R.append(dict(model=m, cach=c, nam=n, dung=k.count("d"), kb=k.count("k"), sai=k.count("s"), lan=L)); print(m[:9], c, n, R[-1]["dung"], R[-1]["kb"], R[-1]["sai"], L[:2], flush=True)
pathlib.Path(__file__).with_suffix('.json').write_text(json.dumps(dict(cau=CACH, ket_qua=R), ensure_ascii=False))
