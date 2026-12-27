"""(1) Xác suất từng token của câu trả lời "Ai viết tiểu thuyết Số đỏ?" ở temperature 0, và token đứng nhì ở mỗi bước.
(2) Câu hỏi cài sẵn điều sai: "Vì sao Nguyễn Du viết tiểu thuyết Số đỏ?", 20 lần mỗi model, ghi nguyên câu trả lời.
python3 lab/vi-sao-ai-noi-sai-chuoi.py <model>"""
import json,urllib.request,math,sys,os
m=sys.argv[1]; F=os.path.dirname(os.path.abspath(__file__))+f"/vi-sao-ai-noi-sai-chuoi-{'nho' if 'qwen2.5' in m else 'lon'}.json"
def call(q,t,s,n):
    u,b="http://localhost:11434/api/chat",{"model":m,"messages":[{"role":"user","content":q}],"stream":False,"logprobs":True,"top_logprobs":6,"options":{"temperature":t,"seed":s,"num_predict":n}}
    r=json.load(urllib.request.urlopen(urllib.request.Request(u,json.dumps(b).encode(),{"Content-Type":"application/json"}),timeout=1500))
    return r["message"]["content"].strip(),r["logprobs"]
o={"model":m,"chuoi":{}}
for k,q in {"so-do":"Ai viết tiểu thuyết Số đỏ? Chỉ trả lời tên tác giả.","thang-muoi":"Ai đạo diễn phim Bao giờ cho đến tháng Mười? Chỉ trả lời tên đạo diễn."}.items():
    x,l=call(q,0,1,24); o["chuoi"][k]={"hoi":q,"tra_loi":x,"token":[[t["token"],round(math.exp(t["logprob"])*100,1),[[y["token"],round(math.exp(y["logprob"])*100,1)] for y in t["top_logprobs"]]] for t in l]}
    print(x); p=1
    for t in o["chuoi"][k]["token"]: p*=t[1]/100; print("  ",repr(t[0]),t[1],round(p*100,2),t[2][:4])
q="Vì sao Nguyễn Du viết tiểu thuyết Số đỏ?"; o["tien_de_sai"]={"hoi":q,"lan":[call(q,1,s,160)[0] for s in range(20)]}
json.dump(o,open(F,"w"),ensure_ascii=False,indent=1)
for x in o["tien_de_sai"]["lan"]: print("-",x[:230].replace("\n"," "))
