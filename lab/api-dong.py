"""Bài api, hình trả lời theo dòng. Ghi lại đủ mốc thời gian của từng mẩu chữ trong một câu trả lời thật, và mười dòng SSE thô đầu tiên của /v1/chat/completions.
Chạy: python3 lab/api-dong.py -> lab/api-dong.json"""
import json, time, urllib.request
import os; CUA = os.environ.get("OLLAMA_CUA", "http://localhost:11434")
m = "qwen3:30b-a3b-instruct-2507"; q = "Bạn là trợ lý của tiệm bánh Lan. Khách hỏi: bánh bông lan trứng muối để được mấy ngày, bảo quản thế nào? Trả lời thành một đoạn khoảng 100 chữ."
def mo(b): return urllib.request.urlopen(urllib.request.Request(CUA + "/v1/chat/completions", json.dumps(b).encode(), {"Content-Type": "application/json"}), timeout=1800)
b = {"model": m, "messages": [{"role": "user", "content": q}], "stream": True, "temperature": 0.7, "max_tokens": 400, "seed": 3}
mo({**b, "stream": False, "max_tokens": 1}).read(); L = []
for i in range(5):
    t0 = time.time(); tho = []; moc = []
    for d in mo({**b, "seed": i}):
        d = d.decode().strip()
        if not d: continue
        if len(tho) < 3 or "DONE" in d or '"finish_reason":"stop"' in d: tho.append(d)
        if d.startswith("data: {"):
            c = json.loads(d[6:])["choices"]
            if c and c[0]["delta"].get("content"): moc.append([round(time.time() - t0, 3), c[0]["delta"]["content"]])
    L.append({"dau": moc[0][0], "cuoi": moc[-1][0], "mau": len(moc), "moc": moc, "tho": tho})
L.sort(key=lambda x: x["cuoi"]); g = L[2]
json.dump({"hoi": q, "model": m, "giua": g, "cac_lan": [{k: x[k] for k in ("dau", "cuoi", "mau")} for x in L]}, open("lab/api-dong.json", "w"), ensure_ascii=False, indent=0)
print(g["tho"], [(x["dau"], x["cuoi"], x["mau"]) for x in L], "".join(x[1] for x in g["moc"]))
