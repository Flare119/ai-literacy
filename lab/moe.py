"""Xem Qwen3 30B-A3B thật sự gọi nhóm nào cho từng token: chạy model từng lớp, thẳng từ file GGUF của Ollama. Cần numpy, torch, tokenizers, và token_gguf.py, attention_qwen.py cùng thư mục.
Đo: nhóm được gọi cho một câu ngắn; độ trùng giữa hai token liền nhau; bao nhiêu nhóm đã bị đụng tới sau n token; chủ đề có quyết định nhóm không; làm tròn bộ chia việc thì bao nhiêu lựa chọn bị đổi."""
import json, os, sys, time, itertools, numpy as np, torch
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from token_gguf import Gguf, tokenizer_qwen
from attention_qwen import giai
TEN = "qwen3:30b-a3b-instruct-2507"; O = os.path.join(os.path.dirname(os.path.abspath(__file__)), "moe.json")
g = Gguf(TEN); tok = tokenizer_qwen(TEN); W = lambda n: torch.tensor(np.array(giai(g, n), dtype=np.float32))
CO = {"Q4_K": 144, "Q6_K": 210}
class Lat:                                   # đọc riêng trọng số của một nhóm, không giải nén cả lớp
    def __init__(s, g, n, i): d, ty, o = g.t[n]; b = d[0] * d[1] // 256 * CO[ty]; s.t = {n: ([d[0], d[1]], ty, o + i * b)}; s.dau = g.dau; s.m = g.m
def nhom(n, i): return torch.tensor(giai(Lat(g, n, i), n))
KHUNG = "<|im_start|>user\n%s<|im_end|>\n<|im_start|>assistant\n"
BAI = {
 "so do": KHUNG % "Ai viết tiểu thuyết Số đỏ? Chỉ trả lời tên tác giả." + "Vũ Trọng Phụng",
 "nau an 1": "Muốn nồi phở bò ngon thì xương phải chần qua nước sôi rồi rửa sạch trước khi hầm. Hầm lửa nhỏ chừng tám tiếng, vớt bọt luôn tay để nước trong. Gừng và hành tây nướng cháy cạnh, cạo bỏ lớp vỏ đen, thả vào nồi cùng hoa hồi, quế, thảo quả đã rang thơm. Nêm muối, nước mắm và một chút đường phèn ở nửa tiếng cuối.",
 "nau an 2": "Cá kho tộ nên chọn cá lóc hoặc cá basa cắt khoanh dày. Ướp cá với nước mắm, đường, tiêu, hành tím băm trong nửa tiếng. Thắng nước màu tới khi ngả nâu cánh gián rồi cho cá vào, đổ nước dừa xâm xấp mặt cá. Kho lửa riu riu cho nước sánh lại, rắc thêm tiêu và ớt, ăn với cơm trắng và rau luộc.",
 "luat 1": "Hợp đồng lao động là sự thỏa thuận giữa người lao động và người sử dụng lao động về việc làm có trả công, tiền lương, điều kiện lao động, quyền và nghĩa vụ của mỗi bên. Người sử dụng lao động phải giao kết hợp đồng trước khi nhận người lao động vào làm việc. Hợp đồng được giao kết bằng văn bản và lập thành hai bản.",
 "luat 2": "Bên thuê nhà có nghĩa vụ trả đủ tiền thuê đúng thời hạn, sử dụng nhà đúng mục đích và giữ gìn tài sản. Bên cho thuê có quyền đơn phương chấm dứt hợp đồng nếu bên thuê không trả tiền trong ba tháng liên tiếp mà không có lý do chính đáng. Bên chấm dứt hợp đồng phải thông báo trước cho bên kia ít nhất ba mươi ngày.",
 "nau an tieng anh": "For a good pot of beef pho, blanch the bones in boiling water and rinse them before simmering. Simmer gently for about eight hours and keep skimming the foam so the broth stays clear. Char the ginger and onion, scrape off the black skin, then add them with toasted star anise, cinnamon and black cardamom. Season with salt, fish sauce and a little rock sugar in the last half hour.",
 "luat tieng anh": "A labour contract is an agreement between the employee and the employer on paid work, wages, working conditions, and the rights and obligations of each party. The employer must sign the contract before the employee starts working. The contract must be made in writing and prepared in two copies. Either party may end it by giving notice at least thirty days in advance.",
 "code": "def tinh_tien(mon, thue=0.08):\n    tong = 0\n    for ten, gia, so_luong in mon:\n        if so_luong <= 0:\n            raise ValueError(f'So luong sai: {ten}')\n        tong += gia * so_luong\n    tien_thue = round(tong * thue)\n    return {'tam_tinh': tong, 'thue': tien_thue, 'tong': tong + tien_thue}\n\nprint(tinh_tien([('pho', 55000, 2), ('tra da', 5000, 3)]))\n",
 "kiem": "Thủ đô của nước Pháp là",
}
def lam_tron(w, bit, khoi=32):               # làm tròn mỗi khối 32 số theo một thang chung, kiểu Q8_0/Q4_0 rút gọn
    a = w.reshape(-1, khoi); m = 2 ** (bit - 1) - 1; s = a.abs().max(1, keepdim=True).values / m
    return (torch.round(a / s) * s).reshape(w.shape)
@torch.no_grad()
def main():
    t0 = time.time(); ids = {k: tok.encode(v).ids for k, v in BAI.items()}
    nhung = W("token_embd.weight"); X = {k: nhung[torch.tensor(i)] for k, i in ids.items()}; del nhung
    f = 1.0 / (1e7 ** (torch.arange(0, 128, 2).float() / 128)); norm = lambda x, w: x * torch.rsqrt(x.pow(2).mean(-1, keepdim=True) + 1e-6) * w
    CHON = {k: np.zeros((48, len(i), 8), np.int16) for k, i in ids.items()}; TRONG = {k: np.zeros((48, len(i), 8), np.float32) for k, i in ids.items()}; DOI = {b: [] for b in (8, 6, 4, 3, 2)}
    for l in range(48):
        b = f"blk.{l}."; w = {n: W(b + n + ".weight") for n in ("attn_norm", "attn_q", "attn_k", "attn_v", "attn_output", "attn_q_norm", "attn_k_norm", "ffn_norm", "ffn_gate_inp")}; H = {}
        tr = {bit: lam_tron(w["ffn_gate_inp"], bit) for bit in DOI}
        for k, x in X.items():
            T = len(x); h = norm(x, w["attn_norm"]); goc = torch.outer(torch.arange(T).float(), f); c, n = goc.cos(), goc.sin()
            xoay = lambda a: torch.cat([a[..., :64] * c - a[..., 64:] * n, a[..., :64] * n + a[..., 64:] * c], -1)
            q = xoay(norm((h @ w["attn_q"].T).view(T, 32, 128), w["attn_q_norm"]).transpose(0, 1)); kk = xoay(norm((h @ w["attn_k"].T).view(T, 4, 128), w["attn_k_norm"]).transpose(0, 1)).repeat_interleave(8, 0); v = (h @ w["attn_v"].T).view(T, 4, 128).transpose(0, 1).repeat_interleave(8, 0)
            a = (q @ kk.transpose(1, 2) / 128 ** .5 + torch.full((T, T), float("-inf")).triu(1)).softmax(-1); X[k] = x = x + (a @ v).transpose(0, 1).reshape(T, 4096) @ w["attn_output"].T
            H[k] = h = norm(x, w["ffn_norm"]); p = (h @ w["ffn_gate_inp"].T).softmax(-1); to, vt = p.topk(8, -1); CHON[k][l] = vt.numpy(); TRONG[k][l] = (to / to.sum(-1, keepdim=True)).numpy()
            goc8 = torch.zeros(T, 128).scatter_(1, vt, 1.)
            for bit in DOI: DOI[bit].append((8 - (goc8 * torch.zeros(T, 128).scatter_(1, (h @ tr[bit].T).topk(8, -1).indices, 1.)).sum(1)).numpy())
        for e in sorted({int(e) for k in X for e in CHON[k][l].ravel()}):
            G, U, D = (nhom(b + n + ".weight", e) for n in ("ffn_gate_exps", "ffn_up_exps", "ffn_down_exps"))
            for k in X:
                t, o = np.nonzero(CHON[k][l] == e)
                if len(t): h = H[k][t]; X[k][t] += ((torch.nn.functional.silu(h @ G.T) * (h @ U.T)) @ D.T) * torch.tensor(TRONG[k][l][t, o])[:, None]
        print(l, round(time.time() - t0), flush=True)
    on, ra = W("output_norm.weight"), W("output.weight"); tiep = {k: tok.decode([int((norm(X[k][-1], on) @ ra.T).argmax())]) for k in X}
    R = {"model": TEN, "chu_ke_tiep": tiep, "so_token": {k: len(i) for k, i in ids.items()}}
    c = CHON["so do"]; R["cau"] = [{"t": tok.decode([i]), "nhom": {str(l): sorted(map(int, c[l, j])) for l in (0, 11, 23, 35, 47)}, "nang": {str(l): [int(c[l, j, 0]), round(float(TRONG["so do"][l, j, 0]), 3)] for l in (0, 11, 23, 35, 47)}} for j, i in enumerate(ids["so do"])]
    dai = [k for k in BAI if k not in ("so do", "kiem")]; trung = lambda A, i, j: np.mean([len(set(A[l, i]) & set(A[l, j])) for l in range(48)])
    R["trung_lien_nhau"] = {k: round(float(np.mean([trung(CHON[k], i, i + 1) for i in range(1, len(ids[k]) - 1)])), 2) for k in dai}
    R["trung_may_rui"] = 8 * 8 / 128
    R["da_dung_toi"] = {k: {n: round(float(np.mean([len(set(CHON[k][l, :n].ravel())) for l in range(48)]) / 128), 3) for n in (1, 2, 5, 10, 20, 50, 80) if n <= len(ids[k])} for k in dai}
    R["da_dung_toi_ca_bay_bai"] = round(float(np.mean([len({e for k in dai for e in CHON[k][l].ravel()}) for l in range(48)]) / 128), 3)
    tan = {k: np.stack([np.bincount(CHON[k][l, 1:].ravel(), minlength=128) for l in range(48)]).astype(float) for k in dai}
    cos = lambda a, b: float(np.mean([(a[l] @ b[l]) / np.linalg.norm(a[l]) / np.linalg.norm(b[l]) for l in range(48)]))
    R["giong_nhau"] = {f"{a} | {b}": round(cos(tan[a], tan[b]), 3) for a, b in itertools.combinations(dai, 2)}
    tong = sum(tan.values()); deu = tong.sum(1, keepdims=True) / 128; R["lech_tai"] = {"nhom_ban_nhat_gap_may_lan_chia_deu": round(float((tong.max(1) / deu[:, 0]).mean()), 2), "nhom_khong_ai_goi": round(float((tong == 0).mean()), 3), "tong_token": int(sum(len(ids[k]) - 1 for k in dai))}
    R["nang_nhat_tb"] = round(float(np.mean([TRONG[k][:, 1:, 0].mean() for k in dai])), 3); R["nhe_nhat_tb"] = round(float(np.mean([TRONG[k][:, 1:, 7].mean() for k in dai])), 3)
    R["lam_tron_bo_chia"] = {bit: {"doi_it_nhat_mot": round(float((np.concatenate(v) > 0).mean()), 4), "nhom_bi_doi_tren_8": round(float(np.concatenate(v).mean()), 3)} for bit, v in DOI.items()}
    json.dump(R, open(O, "w"), ensure_ascii=False, indent=1); print(json.dumps({k: v for k, v in R.items() if k != "cau"}, ensure_ascii=False, indent=1), round(time.time() - t0))
if __name__ == "__main__": main()
