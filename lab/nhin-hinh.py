"""Chữ số cao bao nhiêu điểm ảnh thì còn phân biệt được? Không dùng model AI: một bộ so khuôn thuộc lòng đúng phông chữ đi đọc chữ số đã bị thu nhỏ và thêm nhiễu.
Đây là mức dễ nhất có thể, ảnh thật và model thật khó hơn. Cần Pillow, numpy. Chạy: python3 nhin-hinh.py"""
import json, os, numpy as np
from PIL import Image, ImageDraw, ImageFont
FONT = os.environ.get("FONT", "/System/Library/Fonts/Supplemental/Arial.ttf"); Z = 16; O = os.path.join(os.path.dirname(os.path.abspath(__file__)), "nhin-hinh.json")
def to(cao, x, dx, dy, rong=.85, tren=0):      # vẽ to gấp Z lần, lệch dx, dy phần điểm ảnh, rồi lấy trung bình từng ô: đúng việc thu nhỏ ảnh làm
    c = cao * Z; f = ImageFont.truetype(FONT, round(c / .716)); t = int(np.ceil(cao * tren)); w, h = int(np.ceil(cao * rong)) + 2, cao + 2 + t * 2
    a = Image.new("L", (w * Z, h * Z), 0); ImageDraw.Draw(a).text((Z + dx, Z + c + t * Z + dy), x, 255, f, anchor="ls"); return np.asarray(a, np.float32).reshape(h, Z, w, Z).mean((1, 3)) / 255
rng = np.random.default_rng(0); LECH = range(0, Z, 4); R = {}
nhoe = lambda a: sum(k * np.roll(np.roll(a, i, 0), j, 1) for i, j, k in ((0, 0, .25), (0, 1, .125), (0, -1, .125), (1, 0, .125), (-1, 0, .125), (1, 1, .0625), (1, -1, .0625), (-1, 1, .0625), (-1, -1, .0625)))
for cao in (20, 14, 12, 10, 8, 7, 6, 5, 4, 3):
    khuon = {ten: np.stack([[g(to(cao, x, dx, dy)).ravel() for dx in LECH for dy in LECH] for x in "0123456789"]) for ten, g in (("net", lambda a: a), ("nhoe", nhoe))}
    for ten, nhieu in (("net", .1), ("nhoe", .1), ("nhoe", .2)):
        K = khuon[ten]; sai = np.zeros((10, 10), int); n = 400
        for x in range(10):
            goc = K[x][rng.integers(len(LECH) ** 2, size=n)]; a = goc + rng.normal(0, nhieu, goc.shape); d = ((a[:, None, None] - K[None]) ** 2).sum(-1).min(-1); np.add.at(sai[x], d.argmin(1), 1)
        dung = float(np.trace(sai) / sai.sum()); np.fill_diagonal(s2 := sai.copy(), 0); top = [(f"{i} thành {j}", int(s2[i, j])) for i, j in zip(*np.unravel_index(np.argsort(-s2, None)[:3], s2.shape))]
        R[f"{cao}|{ten}|{nhieu}"] = {"dung_mot_so": round(dung, 4), "dung_ca_sau_so": round(dung ** 6, 4), "hay_nham": top}; print(cao, ten, nhieu, R[f"{cao}|{ten}|{nhieu}"], flush=True)
for cao in (20, 14, 12, 10, 8, 7, 6, 5, 4):        # sáu thanh của chữ "bo", chiều cao vẫn tính theo chữ số cùng cỡ
    CHU = ["bo", "bò", "bó", "bỏ", "bõ", "bọ"]; K = np.stack([[nhoe(to(cao, x, dx, dy, 1.7, .35)).ravel() for dx in LECH for dy in LECH] for x in CHU]); d = 0
    for x in range(6): goc = K[x][rng.integers(len(LECH) ** 2, size=400)]; a = goc + rng.normal(0, .2, goc.shape); d += int((((a[:, None, None] - K[None]) ** 2).sum(-1).min(-1).argmin(1) == x).sum())
    R[f"dau|{cao}|nhoe|0.2"] = round(d / 2400, 4); print("dấu", cao, R[f"dau|{cao}|nhoe|0.2"], flush=True)
json.dump(R, open(O, "w"), ensure_ascii=False, indent=1)
