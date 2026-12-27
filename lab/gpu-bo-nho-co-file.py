"""Cùng model Qwen2.5 3B, ghi ở bốn mức nén nên bốn cỡ file khác nhau: tốc độ ra chữ đổi thế nào?
Ba file Q2_K, Q8_0, F16 được đổi từ bản Q4_K_M bằng llama-quantize --allow-requantize: chỉ dùng để đo tốc độ, không dùng để so chất lượng.
Chạy xen kẽ từng vòng để việc khác trên máy ảnh hưởng đều lên các file. python3 lab/gpu-bo-nho-co-file.py <thư mục chứa gguf> <số vòng>"""
import os,sys
if not os.environ.get("AIL_MOT_MINH"): sys.exit("Đo tốc độ thì máy phải rảnh. Chạy: AIL_MOT_MINH=1 python3 src/xep-hang.py --mot-minh ...")
import json,subprocess,sys,os,statistics as st,datetime
D,V=sys.argv[1],int(sys.argv[2]); B=[l[5:].strip() for l in subprocess.run(["ollama","show","qwen2.5:3b","--modelfile"],capture_output=True,text=True).stdout.splitlines() if l.startswith("FROM /")][0]
F={"Q2_K":f"{D}/q3b-Q2_K.gguf","Q4_K_M":B,"Q8_0":f"{D}/q3b-Q8_0.gguf","F16":f"{D}/q3b-F16.gguf"}
K=[(k,"gpu",[]) for k in F]+[("Q4_K_M","cpu",["-dev","none","-ngl","0","-t","10"]),("F16","cpu",["-dev","none","-ngl","0","-t","10"])]
R={(k,n):{"doc":[],"viet":[]} for k,n,_ in K}
for v in range(V):
    for k,n,x in K:
        o=json.loads(subprocess.run(["llama-bench","-m",F[k],"-p","512","-n","64","-r","1","-o","json",*x],capture_output=True,text=True).stdout)
        for r in o: R[k,n]["doc" if r["n_prompt"] else "viet"].append(round(r["avg_ts"],1))
    print(v,{f"{k}/{n}":(z["doc"][-1],z["viet"][-1]) for (k,n),z in R.items()},os.getloadavg()[0],flush=True)
out={"do_ngay":datetime.datetime.now().isoformat(timespec="minutes"),"cai_dat":"llama-bench, 512 token đọc vào, 64 token viết ra","kq":[{"nen":k,"chay_tren":n,"file_GB":round(os.path.getsize(F[k])/1e9,2),"viet_trung_vi":st.median(z["viet"]),"viet_cao_nhat":max(z["viet"]),"doc_trung_vi":st.median(z["doc"]),"doc_cao_nhat":max(z["doc"]),**z} for (k,n),z in R.items()]}
json.dump(out,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"gpu-bo-nho-co-file.json"),"w"),ensure_ascii=False,indent=1)
