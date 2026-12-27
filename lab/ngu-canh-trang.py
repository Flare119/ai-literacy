"""Một trang chừng 450 chữ tiếng Việt là bao nhiêu token, đếm bằng hai model. Chữ lấy từ các đoạn trong lab/ngu-canh.json. Ghi lab/ngu-canh-trang.json"""
import json,urllib.request
D=" ".join(json.load(open("lab/ngu-canh.json"))["doan"]).split(); r={}
def dem(m,t):
    b={"model":m,"messages":[{"role":"user","content":t}],"stream":False,"options":{"num_predict":1}}
    return json.load(urllib.request.urlopen(urllib.request.Request("http://localhost:11434/api/chat",json.dumps(b).encode(),{"Content-Type":"application/json"}),timeout=600))["prompt_eval_count"]
for m in ("qwen2.5:3b","qwen3:30b-a3b-instruct-2507"):
    n=dem(m,"a"); r[m]=[dem(m," ".join(D[i*450:(i+1)*450]))-n+1 for i in range(5)]
json.dump({"chu_moi_trang":450,"token":r},open("lab/ngu-canh-trang.json","w")); print(r)
