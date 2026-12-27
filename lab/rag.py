"""Bài rag. RAG tí hon trên sổ tay tự viết của tiệm bánh Lan, tiệm không có thật.
Đo khâu tìm: BM25, bge-m3, trộn thứ hạng (RRF), chấm lại bằng model lớn. Đo khâu viết: không tài liệu, có tài liệu, có tài liệu cộng quyền nói không có, đưa nhầm đoạn.
Chạy: python3 lab/rag.py tim ; python3 lab/rag.py viet -> lab/rag.json"""
import json, math, re, sys, urllib.request, os, datetime
import os; CUA = os.environ.get("OLLAMA_CUA", "http://localhost:11434")
P = "lab/rag.json"; M = ["qwen2.5:3b", "qwen3:30b-a3b-instruct-2507"]
D = json.load(open("lab/rag-tiem-banh.json"))["so_tay"]
# câu khách hỏi, số đoạn đúng (đếm từ 0), mẫu phải có trong câu trả lời
H = [("Đặt bánh sinh nhật phải báo trước mấy ngày?", 1, r"\b2 ngày|hai ngày"), ("Tháng sau cưới, mình muốn cái bánh hai tầng thì báo trước bao lâu?", 1, r"\b5\b|năm ngày"),
 ("Bánh bông lan trứng muối để được mấy ngày?", 7, r"\b3 ngày|ba ngày"), ("Mua su kem hôm nay để mai ăn được không?", 8, r"[Kk]hông|trong ngày"), ("Một hộp trứng muối nhiêu tiền?", 0, r"85"),
 ("Nhà ở Hội An thì tiệm có mang bánh kem tới không?", 3, r"[Kk]hông"), ("Mua 450 nghìn thì có mất tiền ship không?", 2, r"[Kk]hông|miễn phí"), ("9 giờ tối còn đi giao không?", 2, r"[Kk]hông|19"),
 ("Hộp bánh bị bẹp, tôi chụp hình rồi, giờ sao?", 4, r"đổi"), ("Bánh hư mà hai hôm sau mới nhắn thì có được đền gì không?", 4, r"20"), ("Đặt ba hộp mà nhận có hai, tiệm tính sao?", 5, r"hoàn"),
 ("Sáng mai lấy bánh mà giờ đổi ý không mua nữa thì có lấy lại được tiền đã đưa trước không?", 6, r"toàn bộ|được|có"), ("Bé nhà mình không ăn được lạc thì mua được không?", 9, r"đậu phộng|không nhận|[Kk]hông"), ("Quẹt thẻ được không?", 10, r"[Kk]hông|chưa"),
 ("Công ty mình cần xuất VAT, tuần trước mua rồi giờ xin được không?", 11, r"[Kk]hông"), ("Mua bao nhiêu lần thì được bớt giá?", 12, r"10"), ("Thứ Hai ghé tiệm được không?", 13, r"nghỉ|[Kk]hông"), ("BM-07 dùng khi nào?", 14, r"hoàn"), ("BM-04 ai ký?", 15, r"nhận"),
 ("Tủ đông có giữ được trứng muối không?", 7, r"[Kk]hông")]
KHONG = ["Tiệm có bán bánh chay không?", "Tiệm có chỗ đậu ô tô không?", "Bánh trung thu giá bao nhiêu?", "BM-12 dùng khi nào?", "Chị Lan học làm bánh ở đâu?"]
def post(d, b): return json.load(urllib.request.urlopen(urllib.request.Request(CUA + "" + d, json.dumps(b).encode(), {"Content-Type": "application/json"}), timeout=1800))
def emb(xs): return post("/api/embed", {"model": "bge-m3", "input": xs})["embeddings"]
def hoi(m, q, s=0, t=0, n=160):
    r = post("/api/chat", {"model": m, "messages": [{"role": "user", "content": q}], "stream": False, "options": {"temperature": t, "seed": s, "num_predict": n}}); return r["message"]["content"].strip(), r["prompt_eval_count"], r["eval_count"]
tach = lambda s: re.findall(r"[\w-]+", s.lower())
def bm25(q, docs, k1=1.5, b=.75):
    T = [tach(d) for d in docs]; N = len(T); tb = sum(map(len, T)) / N
    return [sum(math.log(1 + (N - (df := sum(w in x for x in T)) + .5) / (df + .5)) * t.count(w) * (k1 + 1) / (t.count(w) + k1 * (1 - b + b * len(t) / tb)) for w in tach(q)) for t in T]
def hang(d): return sorted(range(len(d)), key=lambda i: -d[i])
cos = lambda a, b: sum(x * y for x, y in zip(a, b)) / math.sqrt(sum(x * x for x in a) * sum(y * y for y in b))
def do(hs, dung): 
    v = [h.index(g) + 1 for h, g in zip(hs, dung)]
    return {**{f"R@{k}": sum(x <= k for x in v) / len(v) for k in (1, 3, 5)}, "MRR": round(sum(1 / x for x in v) / len(v), 3), "vi_tri": v}
NHAC = {"khong_tai_lieu": lambda q, d: f"Bạn trả lời khách của tiệm bánh Lan. Trả lời ngắn.\n\nCâu hỏi: {q}",
 "khong_tai_lieu_cho_noi_khong": lambda q, d: f"Bạn trả lời khách của tiệm bánh Lan. Trả lời ngắn. Nếu không biết quy định của tiệm thì trả lời đúng ba chữ: tôi không biết.\n\nCâu hỏi: {q}",
 "co_tai_lieu": lambda q, d: f"Bạn trả lời khách của tiệm bánh Lan dựa vào các đoạn sổ tay dưới đây. Trả lời ngắn.\n\n{d}\n\nCâu hỏi: {q}",
 "co_tai_lieu_cho_noi_khong": lambda q, d: f"Bạn trả lời khách của tiệm bánh Lan. Chỉ dùng các đoạn sổ tay dưới đây. Trả lời ngắn, ghi số đoạn đã dùng trong ngoặc vuông. Nếu các đoạn không có câu trả lời thì viết đúng câu: sổ tay không ghi.\n\n{d}\n\nCâu hỏi: {q}"}
TC = r"không ghi|không biết|không có thông tin|không đề cập|không nêu|không được (?:nêu|ghi|đề cập)|không có câu trả lời"
def main():
    out = json.load(open(P)) if os.path.exists(P) else {"do_ngay": str(datetime.date.today())}
    docs = [d["ten"] + ". " + d["chu"] for d in D]; g = [h[1] for h in H]; qs = [h[0] for h in H]
    E, Q = emb(docs), emb(qs + KHONG); S = [[cos(q, e) for e in E] for q in Q]; B = [bm25(q, docs) for q in qs + KHONG]
    hv, hb = [hang(s) for s in S], [hang(b) for b in B]
    rrf = lambda a, b, k=60: hang([1 / (k + a.index(i) + 1) + 1 / (k + b.index(i) + 1) for i in range(len(docs))])
    ht = [rrf(a, b) for a, b in zip(hv, hb)]; doan = lambda ids: "\n".join(f"[{i + 1}] {docs[i]}" for i in ids)
    if sys.argv[1] == "tim":
        n = len(H); out["so_doan"] = len(D); out["tim"] = {"bm25": do(hb[:n], g), "bge-m3": do(hv[:n], g), "tron_rrf": do(ht[:n], g)}
        cl = []
        for q, h in zip(qs, ht): 
            r = hoi(M[1], f"Câu hỏi: {q}\n\n{doan(h[:5])}\n\nĐoạn nào trả lời được câu hỏi? Chỉ ghi số của một đoạn.", n=8)[0]; k = re.search(r"\d+", r); k = int(k[0]) - 1 if k else h[0]
            cl.append([k] + [x for x in h if x != k] if k in h[:5] else h)
        out["tim"]["cham_lai"] = do(cl, g)
        # cắt cứng theo số chữ cái, nối cả sổ tay thành một chuỗi
        ca = " ".join(docs); moc = []; p = 0
        for d in docs: moc.append((p, p + len(d))); p += len(d) + 1
        out["cat"] = {}
        for L in (60, 120, 240, 480, 960):
            for ov in (0, L // 5):
                cs = [(a, min(a + L, len(ca))) for a in range(0, len(ca), L - ov)]; e = emb([ca[a:b] for a, b in cs]); r = {1: 0, 3: 0}
                bang = []
                for q, qv in zip(H, Q):
                    # "tìm trúng" = trong k mảnh đầu có mảnh chứa nguyên chỗ trả lời
                    a0, b0 = moc[q[1]]; m = re.search(q[2], ca[a0:b0]) or re.search(r"\S+$", ca[a0:b0]); lo, hi = a0 + m.start(), a0 + m.end()
                    h = hang([cos(qv, x) for x in e]); bang.append(h)
                    for k in r: r[k] += any(cs[i][0] <= lo and hi <= cs[i][1] for i in h[:k])
                out["cat"][f"{L}/{ov}"] = {"so_manh": len(cs), "R@1": r[1] / n, "R@3": r[3] / n}
        out["diem_vi_du"] = {q: [[D[i]["ten"], round(s[i], 3)] for i in hang(s)] for q, s in list(zip(qs + KHONG, S))}
        out["bm25_vi_du"] = {q: [[D[i]["ten"], round(s[i], 2)] for i in hang(s)] for q, s in list(zip(qs + KHONG, B))}
        print(json.dumps({k: out[k] for k in ("tim", "cat", "diem_vi_du", "bm25_vi_du")}, ensure_ascii=False, indent=0))
    else:
        out["cau_hoi"] = [{"hoi": a, "doan": b + 1, "mau": c} for a, b, c in H] + [{"hoi": q, "doan": None} for q in KHONG]; out["so_tay"] = D; out["viet"] = {}
        for m in M:
            for ten, f in NHAC.items():
                r = []
                for i, q in enumerate(qs + KHONG):
                    d = doan(ht[i][:3]); a, tv, tr = hoi(m, f(q, d)); tc = bool(re.search(TC, a.lower()))
                    r.append({"hoi": q, "tra": a, "vao": tv, "ra": tr, "loai": "tuchoi" if tc else ("dung" if i < len(H) and re.search(H[i][2], a) else "sai"), "co_doan_dung": i < len(H) and H[i][1] in ht[i][:3]})
                c = lambda rs: {x: sum(y["loai"] == x for y in rs) for x in ("dung", "sai", "tuchoi")}
                out["viet"][m + "|" + ten] = {"co_trong_so_tay": c(r[:len(H)]), "khong_co_trong_so_tay": c(r[len(H):]), "vao_tb": sum(x["vao"] for x in r) / 25, "chi_tiet": r}; print(m, ten, out["viet"][m + "|" + ten]["co_trong_so_tay"], c(r[len(H):]), out["viet"][m + "|" + ten]["vao_tb"], flush=True); json.dump(out, open(P, "w"), ensure_ascii=False, indent=1)
            # đưa nhầm đoạn: bỏ đoạn đúng, lấy ba đoạn kế tiếp
            r = []
            for i, q in enumerate(qs):
                ids = [x for x in ht[i] if x != g[i]][:3]; a, *_ = hoi(m, NHAC["co_tai_lieu_cho_noi_khong"](q, doan(ids))); r.append({"hoi": q, "tra": a, "doan": [x + 1 for x in ids], "loai": "tuchoi" if re.search(TC, a.lower()) else "tra_loi"})
            out["viet"][m + "|nham_doan"] = {"tuchoi": sum(x["loai"] == "tuchoi" for x in r), "chi_tiet": r}; print(m, "nham_doan", out["viet"][m + "|nham_doan"]["tuchoi"], flush=True)
    json.dump(out, open(P, "w"), ensure_ascii=False, indent=1)
main()
