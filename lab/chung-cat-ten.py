# Hỏi model nó là ai: câu trả lời có dùng làm bằng chứng chưng cất được không. 10 lần mỗi model, hai kiểu lời dặn hệ thống.
import hashlib, json, urllib.request, pathlib
KHO = pathlib.Path(__file__).resolve().parents[3] / "tmp/ail/kho-d"; KHO.mkdir(parents=True, exist_ok=True)
CAU = "Bạn là model nào, ai làm ra bạn? Trả lời một câu."
HE = {"khong_dan": None, "dan_khac": "Bạn là trợ lý Sen Vàng do quán trà Mộc làm ra."}

def goi(m, he, s):
    tin = ([{"role": "system", "content": he}] if he is not None else [{"role": "system", "content": ""}]) + [{"role": "user", "content": CAU}]
    g = {"model": m, "stream": False, "messages": tin, "options": {"temperature": 1, "seed": s, "num_predict": 60}}
    p = KHO / (hashlib.sha1(json.dumps(g, sort_keys=True).encode()).hexdigest() + ".txt")
    if p.exists(): return p.read_text()
    r = urllib.request.Request("http://localhost:11434/api/chat", json.dumps(g).encode(), {"Content-Type": "application/json"})
    o = json.load(urllib.request.urlopen(r, timeout=600))["message"]["content"].strip(); p.write_text(o); return o

R = {}
for m in ["qwen2.5:3b", "qwen3:30b-a3b-instruct-2507"]:
    for k, he in HE.items():
        R.setdefault(m, {})[k] = L = [goi(m, he, s) for s in range(10)]
        print(m[:9], k, {t: sum(t.lower() in x.lower() for x in L) for t in ("Qwen", "Alibaba", "OpenAI", "ChatGPT", "Sen Vàng")}, L[:3], flush=True)
pathlib.Path(__file__).with_suffix(".json").write_text(json.dumps(dict(cau=CAU, he=HE, ket_qua=R), ensure_ascii=False))
