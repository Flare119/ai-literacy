"""Đo thêm cho bài ve-tu-nhieu: tâm và cỡ hình vẽ ra có trùng một ảnh đã học không. Chạy sau lab/ve-tu-nhieu.py."""
import importlib, json, sys, torch
sys.path.insert(0, "lab")
V = importlib.import_module("ve-tu-nhieu")
nen = torch.tensor(V.NEN, dtype=torch.float32)[None, :, None, None]
def do(y):
    z = ((y + 1) / 2).clamp(0, 1); m = ((z - nen).abs().sum(1) > .3).float(); n = m.sum((1, 2)).clamp(min=1); g = torch.arange(24) + .5
    return torch.stack([(m * g[None, None]).sum((1, 2)) / n, (m * g[None, :, None]).sum((1, 2)) / n, n.sqrt()], 1)
lon, cl = V.bo(5000, 1); nho, cn = V.bo(10, 2); moi, cm = V.bo(300, 99)
A, _ = V.hoc(lon, cl, 6000, "lon"); B, _ = V.hoc(nho, cn, 3000, "nho"); n = 200
c = cn[torch.arange(n) % 10]
R = {}
def trung(y, cy, x, cx, r=1.0):
    d = torch.cdist(do(y), do(x)); d[cy[:, None] != cx[None]] = 99
    return round((d.min(1)[0] < r).float().mean().item(), 3)
ya, yb = V.lay_mau(A, V.nhieu(n, 7), c), V.lay_mau(B, V.nhieu(n, 7), c)
co = torch.isin(cm, cn)
R["model_10_trung_10_anh"] = trung(yb, c, nho, cn)
R["model_5000_trung_10_anh"] = trung(ya, c, nho, cn)
R["anh_that_moi_trung_10_anh"] = trung(moi[co], cm[co], nho, cn)
R["ghi_chu"] = "trùng = cùng hình cùng màu, tâm và cỡ (căn diện tích) lệch tổng dưới 1 điểm ảnh; n=200, cùng lời tả, cùng nhiễu"
print(R); json.dump(R, open("lab/ve-tu-nhieu-do-chep.json", "w"), ensure_ascii=False, indent=1)
