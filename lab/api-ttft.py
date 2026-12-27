"""Bài api. Cùng một câu hỏi, bật và tắt trả lời theo dòng; rồi lời dặn dài gấp mười. Đo tới chữ đầu và tới chữ cuối, 5 lần mỗi kiểu, kèm thời gian đọc đề và viết do Ollama báo.
Chạy: python3 lab/api-ttft.py -> lab/api-ttft.json"""
import json, time, urllib.request, statistics as st, random
import os; CUA = os.environ.get("OLLAMA_CUA", "http://localhost:11434")
m = "qwen3:30b-a3b-instruct-2507"; Q = "\n\nTóm tắt phần trên trong khoảng 80 chữ."
D = open("content/bai/vi-sao-ai-noi-sai.md").read().split(":::tang coche")[0]; C = open("content/bai/luong-tu-hoa.md").read()
def mot(than, dong, s):
    b = {"model": m, "messages": [{"role": "user", "content": than + Q}], "stream": dong, "options": {"temperature": 0, "seed": 1, "num_predict": 120}}
    t = time.time(); r = urllib.request.urlopen(urllib.request.Request(CUA + "/api/chat", json.dumps(b).encode()), timeout=1800); dau = None
    for l in r:
        dau = dau or time.time() - t; j = json.loads(l)
    return {"dau": round(dau, 2), "cuoi": round(time.time() - t, 2), "vao": j["prompt_eval_count"], "ra": j["eval_count"], "nap": j["load_duration"] / 1e9, "doc_de": round(j["prompt_eval_duration"] / 1e9, 3), "viet": round(j["eval_duration"] / 1e9, 2)}
out = {}
for ten, than in (("ngan", D[:900]), ("dai", (D + C)[:9000])):
    for dong in (True, False):
        # số ở đầu đổi mỗi lần để máy không dùng lại phần đề đã đọc
        L = [mot(f"Bản {random.random()}\n" + than, dong, i) for i in range(6)][1:]
        out[f"{ten}|{'dong' if dong else 'mot_cuc'}"] = {"giua": {k: round(st.median(x[k] for x in L), 3) for k in L[0]}, "lan": L}; print(ten, dong, out[f"{ten}|{'dong' if dong else 'mot_cuc'}"]["giua"], flush=True)
json.dump(out, open("lab/api-ttft.json", "w"), ensure_ascii=False, indent=1)
