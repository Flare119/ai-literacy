"""Model khuếch tán đồ chơi: ảnh 24x24 màu, 3 hình x 3 màu, nền kem. Học hai bản: 5.000 ảnh và 10 ảnh, rồi đo ảnh vẽ ra giống ảnh đã học tới đâu.
Chạy qua hàng đợi: python3 src/xep-hang.py --toi-da 600 ../../tools/flux-local/.venv/bin/python lab/ve-tu-nhieu.py
Mặc định là bản ngắn (1.500 và 1.000 vòng) để thử, kết quả ghi vào tmp/ail/e/ve-tu-nhieu-ngan.json, không đụng số của bài.
Thêm --day-du thì học 6.000 và 3.000 vòng: đây là bản cho ra lab/ve-tu-nhieu.json và mọi số trong bài. Có trọng số sẵn thì nạp lại, không học lại."""
import json, math, sys, time, base64, io, os, numpy as np, torch, torch.nn as nn, torch.nn.functional as F
from PIL import Image

S, HINH, MAU = 24, ["tron", "vuong", "tamgiac"], {"do": (.72, .32, .28), "xanh": (.28, .47, .66), "vang": (.80, .64, .28)}
NEN = np.array((.91, .89, .84))
TMP = "../../tmp/ail/e"
dev = "mps" if torch.backends.mps.is_available() else "cpu"


def ve(h, m, cx, cy, r, sang=1.0):
    """Vẽ một hình từ tham số, khử răng cưa bằng cách lấy mẫu 4x4 trong mỗi điểm ảnh."""
    k = 4
    t = (np.arange(S * k) + .5) / k
    X, Y = np.meshgrid(t, t)
    X, Y = X - cx, Y - cy
    if h == 0:
        a = X * X + Y * Y < r * r
    elif h == 1:
        a = np.maximum(abs(X), abs(Y)) < r * .88
    else:
        a = (Y < r * .75) & (abs(X) * 1.75 - r * 1.05 < Y)
    a = a.reshape(S, k, S, k).mean((1, 3))[..., None]
    return NEN * (1 - a) + np.array(list(MAU.values())[m]) * sang * a


def bo(n, seed):
    g = np.random.default_rng(seed)
    x, c = [], []
    for _ in range(n):
        h, m, r = g.integers(3), g.integers(3), g.uniform(4, 8)
        cx, cy = g.uniform(r + .5, S - r - .5, 2)
        x.append(ve(h, m, cx, cy, r, g.uniform(.9, 1.1)))
        c.append(h * 3 + m)
    return torch.tensor(np.array(x), dtype=torch.float32).permute(0, 3, 1, 2) * 2 - 1, torch.tensor(np.array(c))


T = 1000
ab = torch.cos((torch.arange(T + 1) / T + .008) / 1.008 * math.pi / 2) ** 2
ab = (ab / ab[0]).clamp(1e-4, 1)  # alpha gạch ở bước t, lịch cosine


class Khoi(nn.Module):
    def __init__(s, a, b, e=128):
        super().__init__()
        s.n1, s.c1 = nn.GroupNorm(8, a), nn.Conv2d(a, b, 3, padding=1)
        s.n2, s.c2 = nn.GroupNorm(8, b), nn.Conv2d(b, b, 3, padding=1)
        s.e = nn.Linear(e, b)
        s.k = nn.Conv2d(a, b, 1) if a != b else nn.Identity()

    def forward(s, x, e):
        h = s.c1(F.silu(s.n1(x))) + s.e(e)[..., None, None]
        return s.k(x) + s.c2(F.silu(s.n2(h)))


class Mang(nn.Module):
    """U-Net nhỏ 24, 12, 6 điểm ảnh, attention ở tầng 6x6. vao: số kênh vào (3 cho ảnh)."""
    def __init__(s, w=32, vao=3):
        super().__init__()
        s.t = nn.Sequential(nn.Linear(64, 128), nn.SiLU(), nn.Linear(128, 128))
        s.c = nn.Embedding(10, 128)  # nhãn 9 = bỏ trống lời tả
        s.v = nn.Conv2d(vao, w, 3, padding=1)
        s.a, s.b, s.m1 = Khoi(w, w), Khoi(w, 2 * w), Khoi(2 * w, 2 * w)
        s.at = nn.MultiheadAttention(2 * w, 4, batch_first=True)
        s.p = nn.Parameter(torch.zeros(1, 36, 2 * w))
        s.m2, s.d, s.f = Khoi(2 * w, 2 * w), Khoi(4 * w, w), Khoi(2 * w, w)
        s.r = nn.Conv2d(w, vao, 3, padding=1)

    def forward(s, x, t, c):
        q = torch.exp(-math.log(1e4) * torch.arange(32, device=x.device) / 32) * t[:, None]
        e = s.t(torch.cat([q.sin(), q.cos()], 1)) + s.c(c)
        a = s.a(s.v(x), e)
        b = s.b(F.avg_pool2d(a, 2), e)
        m = s.m1(F.avg_pool2d(b, 2), e)
        n, k, h, w = m.shape
        y = m.flatten(2).transpose(1, 2) + s.p
        m = m + s.at(y, y, y, need_weights=False)[0].transpose(1, 2).reshape(n, k, h, w)
        m = s.m2(m, e)
        d = s.d(torch.cat([F.interpolate(m, scale_factor=2), b], 1), e)
        return s.r(s.f(torch.cat([F.interpolate(d, scale_factor=2), a], 1), e))


def hoc(x, c, buoc, ten, seed=0, w=32):
    p = f"{TMP}/{ten}.pt"
    torch.manual_seed(seed)
    vao = x.shape[1]
    net = Mang(w, vao).to(dev)
    if os.path.exists(p):
        d = torch.load(p, map_location=dev)
        net.load_state_dict(d["w"])
        return net.eval(), d["tt"]
    ema = Mang(w, vao).to(dev)
    ema.load_state_dict(net.state_dict())
    o = torch.optim.AdamW(net.parameters(), 1e-3)
    x, c, A = x.to(dev), c.to(dev), ab.to(dev)
    t0, mm, B = time.time(), [], 64
    for i in range(buoc):
        for g in o.param_groups:
            g["lr"] = 1e-3 * min(1, i / 200) * (1 - i / buoc) + 1e-5
        j = torch.randint(len(x), (B,), device=dev)
        t = torch.randint(1, T + 1, (B,), device=dev)
        e = torch.randn(B, vao, S, S, device=dev)
        a = A[t][:, None, None, None]
        cc = torch.where(torch.rand(B, device=dev) < .15, 9, c[j])
        l = F.mse_loss(net(a.sqrt() * x[j] + (1 - a).sqrt() * e, t.float(), cc), e)
        o.zero_grad()
        l.backward()
        o.step()
        mm.append(l.detach())
        if i % 500 == 499:
            print(ten, i + 1, round(time.time() - t0), "giây, mất mát", round(torch.stack(mm[-200:]).mean().item(), 4), flush=True)
        with torch.no_grad():
            for u, v in zip(ema.parameters(), net.parameters()):
                u.lerp_(v, .1 if i < 500 else .005)
    tt = {"giay": round(time.time() - t0), "loss_cuoi": round(torch.stack(mm[-300:]).mean().item(), 4), "duong": [round(torch.stack(mm[k:k + 100]).mean().item(), 4) for k in range(0, buoc, max(100, buoc // 20))]}
    torch.save({"w": ema.state_dict(), "tt": tt}, p)
    return ema.eval(), tt


def nhieu(n, seed, vao=3):
    return torch.randn(n, vao, S, S, generator=torch.Generator().manual_seed(seed)).to(dev)


@torch.no_grad()
def lay_mau(net, z, c, buoc=50, cfg=1.0, tu=T, giu=None):
    """DDIM tất định. tu nhỏ hơn T: bắt đầu giữa đường (ảnh sang ảnh). giu: danh sách để chép lại từng bước."""
    A = ab.to(dev)
    ts = torch.linspace(tu, 0, buoc + 1).round().long()
    x, c = z, c.to(dev)
    for t, s in zip(ts[:-1], ts[1:]):
        tt = torch.full((len(x),), float(t), device=dev)
        e = net(x, tt, c)
        if cfg != 1:
            e0 = net(x, tt, torch.full_like(c, 9))
            e = e0 + cfg * (e - e0)
        x0 = (x - (1 - A[t]).sqrt() * e) / A[t].sqrt()
        if giu is not None:
            giu.append((int(t), x.cpu(), x0.cpu()))
        x = A[s].sqrt() * x0 + (1 - A[s]).sqrt() * e
    return x.cpu()


def mang(x):
    return ((x.permute(1, 2, 0).numpy() + 1) * 127.5).clip(0, 255).round().astype("uint8")


def png(x):
    b = io.BytesIO()
    Image.fromarray(mang(x)).quantize(32, dither=0).save(b, "PNG", optimize=True)  # 32 màu cho nhẹ trang
    return base64.b64encode(b.getvalue()).decode()


def dai(xs):
    """Ghép nhiều ảnh thành một dải ngang."""
    return png(torch.cat(list(xs), 2))


def gan_nhat(y, x):
    """Độ lệch căn quân phương tới ảnh giống nhất trong x, thang 0 tới 1."""
    d = torch.stack([((u[None] - x) ** 2).mean((1, 2, 3)).sqrt() / 2 for u in y])
    return d.min(1)


if __name__ == "__main__":
    lon, cl = bo(5000, 1)
    nho, cn = bo(10, 2)
    moi, _ = bo(300, 99)
    DU = "--day-du" in sys.argv
    A, ia = hoc(lon, cl, 6000, "lon") if DU else hoc(lon, cl, 1500, "lon-ngan")
    B, ib = hoc(nho, cn, 3000, "nho") if DU else hoc(nho, cn, 1000, "nho-ngan")
    R = {"so_tham_so": sum(p.numel() for p in A.parameters()), "hoc": {"5000": ia, "10": ib}}
    n = 200
    c = torch.arange(n) % 9
    ya, yb = lay_mau(A, nhieu(n, 7), c), lay_mau(B, nhieu(n, 7), cn[torch.arange(n) % 10])
    for k, y, tr in (("5000", ya, lon), ("10", yb, nho)):
        v, i = gan_nhat(y, tr)
        R["gan_nhat_" + k] = {"trung_vi": round(v.median().item(), 4), "p10": round(v.quantile(.1).item(), 4), "p90": round(v.quantile(.9).item(), 4), "ty_le_duoi_0_02": round((v < .02).float().mean().item(), 3)}
        R["cap_" + k] = [dai(y[:6]), dai(tr[i[:6]])]
    R["anh_that_moi_so_voi_5000"] = round(gan_nhat(moi, lon)[0].median().item(), 4)
    R["anh_that_moi_so_voi_10"] = round(gan_nhat(moi, nho)[0].median().item(), 4)
    g = []
    k = lay_mau(A, nhieu(4, 11), torch.tensor([0, 4, 8, 1]), 50, giu=g)
    ds = list(range(0, 50, 5))
    R["khu_nhieu"] = {"t": [g[i][0] for i in ds] + [0], "x": [dai(g[i][1]) for i in ds] + [dai(k)], "x0": [dai(g[i][2]) for i in ds] + [dai(k)]}
    json.dump(R, open("lab/ve-tu-nhieu.json" if DU else f"{TMP}/ve-tu-nhieu-ngan.json", "w"), ensure_ascii=False, indent=1)
    print({k: v for k, v in R.items() if not k.startswith(("cap", "khu"))})
    hang = [list(ya[:18]), list(yb[:18]), list(nho) + list(lon[:8])] + [[g[i][q][0] for i in range(0, 50, 3)] + [k[0]] for q in (1, 2)]
    Image.fromarray(mang(torch.cat([torch.cat(h, 2) for h in hang], 1))).resize((18 * 96, 5 * 96), 0).save(f"{TMP}/xem.png")
