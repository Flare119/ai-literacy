"""Đo lại thời gian một phép attention khi máy rảnh, qua hàng đợi:
python3 src/xep-hang.py --mot-minh --toi-da 300 ../../tools/flux-local/.venv/bin/python lab/video-attention.py"""
import json, os, time, torch
dev, d, h, R = "mps", 512, 8, []
for N in (1024, 2048, 4096, 8192, 16384):
    q = torch.randn(1, h, N, d // h, device=dev)
    ts = []
    for r in range(6):
        torch.mps.synchronize()
        t0 = time.perf_counter()
        w = torch.softmax(q @ q.transpose(-1, -2) / (d // h) ** .5, -1) @ q
        torch.mps.synchronize()
        ts.append((time.perf_counter() - t0) * 1000)
    R.append({"token": N, "ms": round(sorted(ts[1:])[2], 2), "cac_lan": [round(t, 1) for t in ts], "bang_gb": round(h * N * N * 4 / 1e9, 2)})
    print(R[-1], flush=True)
    json.dump({"tai_may_luc_do": os.getloadavg(), "attention": R}, open("lab/video-attention.json", "w"), indent=1)
    del q, w
