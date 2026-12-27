"""Ba phép đo cho bài video.
1. Model đồ chơi vẽ 6 khung rời nhau so với vẽ cả 6 khung một lúc (hình chạy đều trên nền kem, 24x24).
2. Số token của clip theo cách nén của Wan 2.1 (4x8x8, miếng 1x2x2).
3. Thời gian một lớp attention thật trên máy này khi số token tăng dần."""
import importlib, json, sys, time, numpy as np, torch, torch.nn.functional as F
sys.path.insert(0, "lab")
V = importlib.import_module("ve-tu-nhieu")
dev, S, K = V.dev, V.S, 6


def clip(n, seed):
    g = np.random.default_rng(seed)
    X, C = [], []
    for _ in range(n):
        h, m, r = g.integers(3), g.integers(3), g.uniform(4, 6)
        a, b = g.uniform(r + .5, S - r - .5, 2), g.uniform(r + .5, S - r - .5, 2)
        s = g.uniform(.9, 1.1)
        X.append(np.concatenate([V.ve(h, m, *(a + (b - a) * i / (K - 1)), r, s) for i in range(K)], 2))
        C.append(h * 3 + m)
    return torch.tensor(np.array(X), dtype=torch.float32).permute(0, 3, 1, 2) * 2 - 1, torch.tensor(np.array(C))


nen = torch.tensor(V.NEN, dtype=torch.float32)[None, :, None, None]


def tam(y):
    z = ((y + 1) / 2).clamp(0, 1)
    m = ((z - nen).abs().sum(1) > .3).float()
    n = m.sum((1, 2)).clamp(min=1)
    g = torch.arange(S) + .5
    return torch.stack([(m * g[None, None]).sum((1, 2)) / n, (m * g[None, :, None]).sum((1, 2)) / n], 1), n


def giat(y):
    """y: n x K x 3 x S x S. Độ giật = độ dài trung bình của (bước đi khung này trừ bước đi khung trước), điểm ảnh; đổi cỡ = biến động diện tích."""
    t, n = tam(y.flatten(0, 1))
    t, n = t.reshape(-1, K, 2), n.reshape(-1, K)
    v = t[:, 1:] - t[:, :-1]
    return {"giat": round((v[:, 1:] - v[:, :-1]).norm(dim=2).mean().item(), 2), "buoc_di": round(v.norm(dim=2).mean().item(), 2), "doi_co": round((n.std(1) / n.mean(1)).mean().item(), 3)}


if __name__ == "__main__":
    x, c = clip(6000, 5)
    net, tt = V.hoc(x, c, 4000, "clip")
    xa, ca = V.bo(5000, 1)
    anh, _ = V.hoc(xa, ca, 6000, "lon")
    n = 90
    k = torch.arange(n) % 9
    gop = V.lay_mau(net, V.nhieu(n, 3, 3 * K), k).reshape(n, K, 3, S, S)
    roi = V.lay_mau(anh, V.nhieu(n * K, 4), k.repeat_interleave(K)).reshape(n, K, 3, S, S)
    zz = V.nhieu(n, 4).repeat_interleave(K, 0)
    that = clip(n, 88)[0].reshape(n, K, 3, S, S)
    R = {"hoc_clip": tt, "tham_so_clip": sum(p.numel() for p in net.parameters()), "that": giat(that), "gop": giat(gop), "roi": giat(roi)}
    R["anh"] = {"roi": [V.dai(roi[i]) for i in (0, 4, 8)], "gop": [V.dai(gop[i]) for i in (0, 4, 8)]}
    print({a: b for a, b in R.items() if a != "anh"})
    R["attention"] = []
    d, h = 512, 8
    for N in (1024, 2048, 4096, 8192, 16384):
        q = torch.randn(1, h, N, d // h, device=dev)
        ts = []
        for r in range(6):
            if dev == "mps": torch.mps.synchronize()
            t0 = time.perf_counter()
            w = torch.softmax(q @ q.transpose(-1, -2) / (d // h) ** .5, -1) @ q
            if dev == "mps": torch.mps.synchronize()
            ts.append(time.perf_counter() - t0)
        R["attention"].append({"token": N, "ms": round(sorted(ts[1:])[2] * 1000, 2), "bang_gb": round(h * N * N * 4 / 1e9, 2)})
        print(R["attention"][-1])
        del q, w
    json.dump(R, open("lab/video.json", "w"), ensure_ascii=False, indent=1)
