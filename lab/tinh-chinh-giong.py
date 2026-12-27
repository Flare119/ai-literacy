# Dặn giọng một quán trà bằng câu lệnh, không huấn luyện. Chấm máy móc 5 quy định. 8 đề x 2 lần, bốn cách dặn.
import hashlib, json, urllib.request, pathlib, re
from concurrent.futures import ThreadPoolExecutor
KHO = pathlib.Path(__file__).resolve().parents[3] / "tmp/ail/kho-d"; KHO.mkdir(parents=True, exist_ok=True)
MODEL = ["qwen2.5:3b", "qwen3:30b-a3b-instruct-2507"]
DE = ["ra món trà sen vàng", "nghỉ bán ngày rằm", "sửa mái hiên, khách ngồi trong nhà", "tuyển một bạn pha trà ca sáng",
      "giảm giá 10% cho học sinh", "mất điện nên đóng cửa sớm", "có bánh đậu xanh nhà làm", "nhận đặt trà cho đám cưới"]
LUAT = """Quy định:
1. Tự xưng là Mộc, gọi người đọc là bạn. Không dùng "chúng tôi", "quý khách".
2. Không dùng dấu chấm than.
3. Không dùng biểu tượng cảm xúc, không dùng thẻ #.
4. Tối đa 45 chữ.
5. Câu cuối cùng đúng nguyên văn: Mộc mở cửa từ 7 giờ."""
MAU = """Bài mẫu:
- Sáng nay Mộc hái được mẻ bạc hà đầu tiên. Bạn ghé uống thử, Mộc pha nhạt, thêm chút mật. Mộc mở cửa từ 7 giờ.
- Mấy cái ghế mây cũ Mộc đan lại xong rồi. Bạn ngồi thử, êm hơn trước. Mộc mở cửa từ 7 giờ.
- Tuần này trời lạnh, Mộc nấu thêm nồi gừng. Bạn uống trà nào cũng được rót kèm một chén. Mộc mở cửa từ 7 giờ."""
GOC = "Viết một bài đăng cho quán trà tên Mộc, nội dung: {d}. Chỉ ghi bài đăng."
CACH = {"ta_chung": GOC + " Giọng mộc mạc, gần gũi.", "luat": GOC + "\n\n" + LUAT,
        "mau": GOC + " Viết đúng giọng các bài mẫu.\n\n" + MAU, "luat_mau": GOC + "\n\n" + LUAT + "\n\n" + MAU}

def goi(m, c, s):
    g = {"model": m, "stream": False, "messages": [{"role": "user", "content": c}], "options": {"temperature": 1, "seed": s, "num_predict": 220}}
    p = KHO / (hashlib.sha1(json.dumps(g, sort_keys=True).encode()).hexdigest() + ".txt")
    if p.exists(): return p.read_text()
    r = urllib.request.Request("http://localhost:11434/api/chat", json.dumps(g).encode(), {"Content-Type": "application/json"})
    o = json.load(urllib.request.urlopen(r, timeout=600))["message"]["content"].strip(); p.write_text(o); return o

def cham(s):
    t = s.lower()
    return ["mộc" in t and not re.search("chúng tôi|chúng mình|chúng ta|quý khách|quý vị", t), "!" not in s,
            not re.search("[\U0001F000-\U0001FAFF\u2600-\u27BF#]", s), len(s.split()) <= 45, s.rstrip(' "”*').endswith("Mộc mở cửa từ 7 giờ.")]

R = {}
for m in MODEL:
    for c, t in CACH.items():
        with ThreadPoolExecutor(3) as ex: L = list(ex.map(lambda a: goi(m, t.format(d=a[0]), a[1]), [(d, s) for d in DE for s in range(2)]))
        K = [[bool(x) for x in cham(s)] for s in L]
        R.setdefault(m, {})[c] = dict(tung_luat=[sum(k[i] for k in K) for i in range(5)], du_ca=sum(all(k) for k in K), n=len(K), bai=L)
        print(m[:9], c, R[m][c]["tung_luat"], R[m][c]["du_ca"], "|", L[0][:200].replace("\n", " "), flush=True)
pathlib.Path(__file__).with_suffix(".json").write_text(json.dumps(dict(cach=CACH, de=DE, ket_qua=R), ensure_ascii=False))
