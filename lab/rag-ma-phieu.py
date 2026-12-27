"""Bài rag, hai phép thử thêm. 1: giả sử tiệm có 40 mẫu phiếu gần giống hệt nhau, hỏi bằng mã, so tìm theo nghĩa, theo từ khoá, trộn. 2: 20 câu hỏi của rag.py bỏ hết dấu tiếng Việt.
Chạy: python3 lab/rag-ma-phieu.py -> lab/rag-ma-phieu.json"""
import sys, json, unicodedata, itertools
sys.path.insert(0, "lab"); sys.argv = ["rag.py", "khong"]; src = open("lab/rag.py").read().replace("\nmain()\n", "\n"); exec(src)
VIEC = ["hoàn tiền", "nhập bột", "nhập trứng", "đổi ca", "xin nghỉ", "mượn dụng cụ", "sửa lò", "huỷ bánh cũ", "kiểm kho", "tạm ứng"]; AI = ["chị Lan", "bếp trưởng", "thu ngân", "người giao hàng"]
L = [(f"BM-{i + 1:02d}", v, a) for i, (a, v) in enumerate(itertools.product(AI, VIEC))]
docs = [f"Phiếu {m}. Mẫu {m} dùng khi {v}, phải có chữ ký của {a}." for m, v, a in L]; qs = [f"Phiếu {m} dùng khi nào?" for m, *_ in L]; g = list(range(40))
def ba(docs, qs, g):
    E, Q = emb(docs), emb(qs); hv = [hang([cos(q, e) for e in E]) for q in Q]; hb = [hang(bm25(q, docs)) for q in qs]
    rrf = lambda a, b: hang([1 / (61 + a.index(i)) + 1 / (61 + b.index(i)) for i in range(len(docs))])
    ht = [rrf(a, b) for a, b in zip(hv, hb)]; return {"bge-m3": do(hv, g), "bm25": do(hb, g), "tron_rrf": do(ht, g)}, hv, ht, [[round(cos(q, e), 3) for e in E] for q in Q]
bo = lambda s: "".join(c for c in unicodedata.normalize("NFD", s.replace("đ", "d").replace("Đ", "D")) if not unicodedata.combining(c))
r1, hv, ht, S = ba(docs, qs, g); r2, hv2, ht2, S2 = ba([d["ten"] + ". " + d["chu"] for d in D], [bo(h[0]) for h in H], [h[1] for h in H])
bd = [d["ten"] + ". " + d["chu"] for d in D]; g2 = [h[1] for h in H]
i = next(k for k in range(len(H)) if g2[k] not in hv2[k][:3]); q0 = bo(H[i][0]); vd = {"hoi": q0, "diem": [[D[j]["ten"], S2[i][j]] for j in hv2[i][:5]], "dung": D[g2[i]]["ten"], "diem_doan_dung": S2[i][g2[i]], "hang": hv2[i].index(g2[i]) + 1}
q = NHAC["co_tai_lieu_cho_noi_khong"](q0, "\n".join(f"[{j + 1}] {bd[j]}" for j in hv2[i][:3])); vd["cau_lenh"] = q; vd["tra_loi"] = {m: [hoi(m, q, s, .7)[0] for s in range(5)] for m in M}
out = {"phieu": r1, "bo_dau": r2, "vi_du_bo_dau": vd, "so_doan": 40}; json.dump(out, open("lab/rag-ma-phieu.json", "w"), ensure_ascii=False, indent=1); print(json.dumps(out, ensure_ascii=False, indent=1))
