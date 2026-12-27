# Mô hình chia việc, bản rút gọn theo Acemoglu (2024), "The Simple Macroeconomics of AI".
# Chạy: python3 nang-suat.py   (không cần cài gì thêm)

def tang_10_nam(e, a, c, l):
    """Mức tăng năng suất tổng hợp sau 10 năm.
    e: phần việc (tính theo tiền công) mà AI chạm tới được
    a: trong số đó, phần đáng giao cho AI trong 10 năm tới
    c: ở việc đã giao, chi phí lao động bớt được bao nhiêu
    l: tiền công chiếm bao nhiêu trong chi phí làm ra việc đó"""
    return e * a * c * l

def moi_nam(g, nam=10):
    return (1 + g) ** (1 / nam) - 1

def pt(x, n=2):
    return f"{x * 100:.{n}f}%".replace(".", ",")

print("1. Đổi từng giả định, giữ các giả định khác như bài gốc")
kich_ban = [
    ("Bài gốc của Acemoglu",                0.20, 0.23, 0.27, 0.535),
    ("Tiết kiệm 36% thay vì 27%",           0.20, 0.23, 0.36, 0.535),
    ("Giao được nửa số việc chạm tới",      0.20, 0.50, 0.27, 0.535),
    ("Giao được hết số việc chạm tới",      0.20, 1.00, 0.27, 0.535),
    ("Chạm tới 40% việc, giao hết, bớt 40%", 0.40, 1.00, 0.40, 0.535),
]
for ten, e, a, c, l in kich_ban:
    g = tang_10_nam(e, a, c, l)
    print(f"  {ten:38s} phần việc đổi {pt(e * a, 1):>6s}   10 năm {pt(g):>6s}   mỗi năm {pt(moi_nam(g), 3)}")

print("\n2. Tách việc dễ học và việc khó học (bài gốc, mục 5)")
de, kho = 0.033, 0.046 - 0.033
g2 = de * 0.144 + kho * 0.037
print(f"  việc dễ {pt(de, 1)} × 14,4% + việc khó {pt(kho, 1)} × 3,7% = {pt(g2)}")

print("\n3. Tính ngược: muốn ra con số của người lạc quan thì phải tin điều gì")
# Goldman Sachs đoán sản lượng trên mỗi giờ làm, đã gồm phần do thêm máy móc.
# Đổi về năng suất tổng hợp bằng tỉ lệ của Acemoglu: năng suất tổng hợp 0,66% thì GDP 0,93%.
VON = 0.93 / 0.66
for ten, diem, co_may in [("Aghion và Bunel, 0,68 điểm mỗi năm", 0.0068, False), ("Goldman Sachs, 1,5 điểm mỗi năm", 0.015, True)]:
    can = (1 + diem) ** 10 - 1
    if co_may:
        print(f"  {ten}: 10 năm cần {pt(can, 1)} sản lượng mỗi giờ, tức {pt(can / VON, 1)} năng suất tổng hợp")
        can = can / VON
    else:
        print(f"  {ten}: 10 năm cần {pt(can, 1)} năng suất tổng hợp")
    for c in (0.27, 0.50):
        print(f"     nếu mỗi việc bớt {pt(c, 0)} chi phí lao động: e × a = {pt(can / (c * 0.535), 0)} tổng số việc")

print("\n4. Bảng dò: 10 năm tăng bao nhiêu, với e = 20% và l = 0,535")
cs = (0.14, 0.27, 0.40)
print("   a \\ c   " + "".join(f"{pt(c, 0):>9s}" for c in cs))
for a in (0.10, 0.23, 0.50, 1.00):
    print(f"   {pt(a, 0):>5s}   " + "".join(f"{pt(tang_10_nam(0.20, a, c, 0.535)):>9s}" for c in cs))
