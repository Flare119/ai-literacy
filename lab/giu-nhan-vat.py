"""Mặt đồ chơi: mỗi khuôn mặt là 8 con số, mỗi số rải theo phân phối chuẩn. Với phân phối này máy khử nhiễu tốt nhất tính được bằng công thức,
nên không cần huấn luyện: nhiễu dự đoán = sqrt(1 - a) * x_t khi không có điều kiện.
Đo mặt lệch bao nhiêu khi: vẽ lại từ đầu, vẽ đè ở nhiều mức, đưa ảnh mẫu, sửa nối đuôi so với sửa từ ảnh gốc.
Đơn vị: 100% = khoảng cách trung bình giữa hai người lạ."""
import json, math, numpy as np
D, T = 8, 1000
ab = np.cos((np.arange(T + 1) / T + .008) / 1.008 * math.pi / 2) ** 2
ab = np.clip(ab / ab[0], 1e-4, 1)
g = np.random.default_rng(0)


def khu_nhieu(x, tu=T, buoc=50, mau=None, mo=None):
    """DDIM. mau: 8 số của ảnh mẫu đọc được (có sai số), mo: độ sai của phép đọc. Có ảnh mẫu thì phân phối co lại quanh mẫu."""
    tb, ps = (0, 1) if mau is None else (mau / (1 + mo ** 2), mo ** 2 / (1 + mo ** 2))
    ts = np.linspace(tu, 0, buoc + 1).round().astype(int)
    for t, s in zip(ts[:-1], ts[1:]):
        a, b = ab[t], ab[s]
        x0 = tb + math.sqrt(a) * ps * (x - math.sqrt(a) * tb) / (a * ps + 1 - a)
        e = (x - math.sqrt(a) * x0) / math.sqrt(1 - a)
        x = math.sqrt(b) * x0 + math.sqrt(1 - b) * e
    return x


N = 4000
goc = g.normal(size=(N, D))
la = np.linalg.norm(goc - g.normal(size=(N, D)), axis=1).mean()
lech = lambda y, x=goc: float(round(np.linalg.norm(y - x, axis=1).mean() / la * 100, 1))
R = {"nguoi_la": round(float(la), 3), "ve_lai": lech(khu_nhieu(g.normal(size=(N, D))))}


def de(x, s, **k):
    t = int(s * T)
    return khu_nhieu(math.sqrt(ab[t]) * x + math.sqrt(1 - ab[t]) * g.normal(size=x.shape), t, **k)


R["de"] = [{"s": s, "lech": lech(de(goc, s))} for s in (.05, .1, .2, .3, .4, .5, .6, .8, 1.0)]
R["mau"] = [{"mo": mo, "lech": lech(khu_nhieu(g.normal(size=(N, D)), mau=goc + mo * g.normal(size=(N, D)), mo=mo))} for mo in (.1, .2, .35, .5, 1.0)]
s = .15
noi, x = [], goc
for i in range(10):
    x = de(x, s)
    noi.append(lech(x))
R["noi_duoi"] = {"s": s, "noi_duoi": noi, "tu_goc": [lech(de(goc, s)) for _ in range(10)]}
print(json.dumps(R, ensure_ascii=False))

# số liệu cho hình: một người gốc và các bản vẽ
g = np.random.default_rng(12)
m = np.array([.5, -.9, .8, -.3, 1.0, -.7, .6, .9])
hop = lambda x: [round(float(v), 2) for v in x]
H = {"goc": hop(m), "lai": [hop(khu_nhieu(g.normal(size=D))) for _ in range(5)]}
eps = [g.normal(size=D) for _ in range(5)]
H["de"] = {str(q): [hop(khu_nhieu(math.sqrt(ab[int(q * T)]) * m + math.sqrt(1 - ab[int(q * T)]) * e, int(q * T))) for e in eps] for q in (.1, .3, .5, .8)}
H["mau"] = [hop(khu_nhieu(g.normal(size=D), mau=m + .2 * g.normal(size=D), mo=.2)) for _ in range(5)]
d = lambda y: round(float(np.linalg.norm(np.array(y) - m) / la * 100))
x, H["noi"] = m, []
for i in range(5):
    for _ in range(2): x = de(x, s)
    H["noi"].append(hop(x))
H["tu_goc"] = [hop(de(m, s)) for _ in range(5)]
H["lech"] = {"lai": [d(y) for y in H["lai"]], "mau": [d(y) for y in H["mau"]], "noi": [d(y) for y in H["noi"]], "tu_goc": [d(y) for y in H["tu_goc"]], **{"de" + q: [d(y) for y in v] for q, v in H["de"].items()}}
print(H["lech"])
json.dump({**R, "hinh": H}, open("lab/giu-nhan-vat.json", "w"), ensure_ascii=False, indent=1)
