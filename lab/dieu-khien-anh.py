"""Vặn ba núm trên model đồ chơi của lab/ve-tu-nhieu.py: mức bám lệnh (CFG), số bước, seed; thêm phép vẽ đè lên ảnh có sẵn.
Chạy sau lab/ve-tu-nhieu.py. Chấm đúng lệnh bằng một mạng phân loại học riêng trên ảnh thật."""
import importlib, json, math, sys, numpy as np, torch, torch.nn as nn, torch.nn.functional as F
sys.path.insert(0, "lab")
V = importlib.import_module("ve-tu-nhieu")
dev, S = V.dev, V.S
x, c = V.bo(5000, 1)
net, _ = V.hoc(x, c, 6000, "lon")

# người chấm: mạng tích chập nhỏ, 9 nhãn
torch.manual_seed(3)
cham = nn.Sequential(nn.Conv2d(3, 32, 3, 2, 1), nn.ReLU(), nn.Conv2d(32, 64, 3, 2, 1), nn.ReLU(), nn.Flatten(), nn.Linear(64 * 36, 128), nn.ReLU(), nn.Linear(128, 9)).to(dev)
o = torch.optim.Adam(cham.parameters(), 1e-3)
for i in range(1500):
    j = torch.randint(len(x), (128,))
    q = x[j].to(dev)
    l = F.cross_entropy(cham(q + .05 * torch.randn_like(q)), c[j].to(dev))
    o.zero_grad(); l.backward(); o.step()
xt, ct = V.bo(500, 77)
diem = lambda y, k: (cham(y.clamp(-1, 1).to(dev)).argmax(1).cpu() == k).float().mean().item()
nen = torch.tensor(V.NEN, dtype=torch.float32)[None, :, None, None]


def do(y):
    """Đo vùng hình: độ bão hoà màu, tâm, diện tích. y thang -1 tới 1, chưa cắt."""
    z = (y + 1) / 2
    zc = z.clamp(0, 1)
    m = ((zc - nen).abs().sum(1) > .3).float()
    n = m.sum((1, 2)).clamp(min=1)
    bh = (zc.max(1)[0] - zc.min(1)[0]) / zc.max(1)[0].clamp(min=.01)
    g = torch.arange(S) + .5
    cx, cy = (m * g[None, None, :]).sum((1, 2)) / n, (m * g[None, :, None]).sum((1, 2)) / n
    return {"bao_hoa": (bh * m).sum((1, 2)) / n, "tam": torch.stack([cx, cy], 1), "dt": n, "tran": ((z > 1.02) | (z < -.02)).any(1).float().mean((1, 2))}


R = {"nguoi_cham_dung_anh_that": round(diem(xt, ct), 3), "bao_hoa_anh_that": round(do(x[:500])["bao_hoa"].mean().item(), 3)}
n = 270
k = torch.arange(n) % 9
z = V.nhieu(n, 21)
mau = [(0, 0), (4, 13), (8, 26), (1, 37)]  # nhãn, chỉ số mẫu
idx = torch.tensor([0, 4, 8, 1])
zi = V.nhieu(4, 5)
R["cfg"] = []
for w in (0, 1, 2, 4, 7, 12, 20):
    y = V.lay_mau(net, z, k, 50, cfg=w)
    d = do(y)
    # đa dạng: trong cùng một nhãn, tâm hình tản ra bao xa (độ lệch chuẩn, tính bằng điểm ảnh)
    tan = torch.stack([d["tam"][k == q].std(0).mean() for q in range(9)]).mean()
    R["cfg"].append({"w": w, "dung": round(diem(y, k), 3), "bao_hoa": round(d["bao_hoa"].mean().item(), 3), "tran": round(d["tran"].mean().item(), 3), "tan": round(tan.item(), 2), "dt": round(d["dt"].mean().item(), 1), "anh": V.dai(V.lay_mau(net, zi, idx, 50, cfg=w))})
    print({a: b for a, b in R["cfg"][-1].items() if a != "anh"})

chuan = V.lay_mau(net, z, k, 500)
R["buoc"] = []
for b in (1, 2, 4, 8, 15, 25, 50, 100):
    y = V.lay_mau(net, z, k, b)
    R["buoc"].append({"buoc": b, "dung": round(diem(y, k), 3), "lech": round((((y - chuan) ** 2).mean((1, 2, 3)).sqrt() / 2).mean().item(), 4), "anh": V.dai(V.lay_mau(net, zi, idx, b))})
    print({a: q for a, q in R["buoc"][-1].items() if a != "anh"})

# seed: cùng nhiễu, đổi lời tả
z9 = V.nhieu(60, 31)
ys = [V.lay_mau(net, z9, torch.full((60,), q)) for q in range(9)]
t = torch.stack([do(y)["tam"] for y in ys])
cung = torch.stack([(t[a] - t[b]).norm(dim=1).mean() for a in range(9) for b in range(a)]).mean()
khac = torch.stack([(t[a] - t[b].roll(1, 0)).norm(dim=1).mean() for a in range(9) for b in range(a)]).mean()
lap = V.lay_mau(net, z9, torch.full((60,), 0))
R["seed"] = {"cach_tam_cung_seed": round(cung.item(), 2), "cach_tam_khac_seed": round(khac.item(), 2), "chay_lai_y_het": bool(torch.equal(lap, ys[0])), "anh_cung_seed": V.dai([ys[q][7] for q in (0, 1, 2, 3, 6)]), "anh_khac_seed": V.dai([ys[0][q] for q in (7, 8, 9, 10, 11)])}
print({a: b for a, b in R["seed"].items() if a[:3] != "anh"})

# vẽ đè lên ảnh có sẵn: ảnh gốc hình tròn đỏ, lời tả "vuông xanh"
g = torch.tensor(np.array([V.ve(0, 0, 8 + 8 * (i % 2), 9 + 6 * (i // 2 % 2), 6) for i in range(60)]), dtype=torch.float32).permute(0, 3, 1, 2) * 2 - 1
e = V.nhieu(60, 41).cpu()
R["de"] = {"goc": V.dai(g[:4]), "muc": []}
for s in (.2, .3, .4, .5, .6, .7, .8, .9, 1.0):
    T0 = int(s * V.T)
    a = V.ab[T0]
    y = V.lay_mau(net, (a.sqrt() * g + (1 - a).sqrt() * e).to(dev), torch.full((60,), 4), max(4, int(50 * s)), cfg=3, tu=T0)
    R["de"]["muc"].append({"s": s, "theo_loi": round(diem(y, torch.full((60,), 4)), 3), "con_goc": round(diem(y, torch.full((60,), 0)), 3), "tam_lech": round((do(y)["tam"] - do(g)["tam"]).norm(dim=1).mean().item(), 2), "anh": V.dai(y[:4])})
    print({a: b for a, b in R["de"]["muc"][-1].items() if a != "anh"})
json.dump(R, open("lab/dieu-khien-anh.json", "w"), ensure_ascii=False, indent=1)
