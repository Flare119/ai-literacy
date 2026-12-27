# Chấm một sổ dự đoán bằng điểm Brier. Chạy: python3 nghe-du-doan.py
# Mười dòng dưới đây là ví dụ đặt ra để tính, không phải lời đoán thật của ai.
so = [  # (câu đoán, xác suất đã ghi, kết quả: 1 là xảy ra, 0 là không)
    ("Hãng A ra model mới trước tháng 6", 0.9, 1),
    ("Giá gói tháng không tăng trong năm", 0.8, 1),
    ("Trường con tôi cấm AI trong học kỳ này", 0.8, 0),
    ("Công ty tôi mua công cụ AI trước tháng 9", 0.7, 1),
    ("App X có tiếng Việt trước cuối năm", 0.7, 1),
    ("Hãng B hạ giá một nửa trong năm", 0.6, 0),
    ("Có luật mới về nhãn AI trong quý 1", 0.3, 0),
    ("Model C bị rút khỏi thị trường", 0.2, 0),
    ("Hãng D bị phạt vì lộ dữ liệu", 0.2, 1),
    ("Tôi bỏ hẳn công cụ đang dùng", 0.1, 0),
]

def brier(ds):
    return sum((p - y) ** 2 for _, p, y in ds) / len(ds)

diem = brier(so)
moc = brier([(c, 0.5, y) for c, _, y in so])
print(f"Điểm Brier của sổ: {diem:.3f}")
print(f"Nếu câu nào cũng nói 50%: {moc:.3f}")
print(f"Hơn mốc: {1 - diem / moc:.2f}")

nhom = [("Từ 70% trở lên", lambda p: p >= 0.7),
        ("Từ 40% tới dưới 70%", lambda p: 0.4 <= p < 0.7),
        ("Dưới 40%", lambda p: p < 0.4)]
for ten, thuoc in nhom:
    ds = [(p, y) for _, p, y in so if thuoc(p)]
    tb = sum(p for p, _ in ds) / len(ds)
    xr = sum(y for _, y in ds) / len(ds)
    print(f"{ten}: {len(ds)} câu, nói trung bình {tb:.0%}, xảy ra {xr:.0%}")
