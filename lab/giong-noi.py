"""Giọng máy đọc tiếng Việt của macOS (say -v Linh), phổ âm thanh, bỏ pha rồi dựng lại bằng Griffin-Lim, mel.
Chạy: ../../tools/flux-local/.venv/bin/python lab/giong-noi.py . Phần Whisper: lab/giong-noi-whisper.py"""
import base64, io, json, os, subprocess, wave, numpy as np
from PIL import Image
TMP, SR = "../../tmp/ail/e", 16000


def doc(chu, ten):
    f = f"{TMP}/{ten}.wav"
    if not os.path.exists(f):
        subprocess.run(["say", "-v", "Linh", "-o", f, "--data-format=LEI16@16000", chu], check=True)
    w = wave.open(f)
    return np.frombuffer(w.readframes(w.getnframes()), "<i2").astype(float) / 32768


N, H = 512, 128
cs = np.hanning(N + 1)[:-1]


def stft(x, N=N, H=H):
    c = np.hanning(N + 1)[:-1]
    x = np.pad(x, N)
    return np.array([np.fft.rfft(x[i:i + N] * c) for i in range(0, len(x) - N, H)])


def istft(S, n):
    y, w = np.zeros(len(S) * H + N), np.zeros(len(S) * H + N)
    for i, k in enumerate(np.fft.irfft(S, N, axis=1)):
        y[i * H:i * H + N] += k * cs
        w[i * H:i * H + N] += cs ** 2
    return (y / np.maximum(w, 1e-8))[N:N + n]


def mel(nb=80):
    m = lambda f: 2595 * np.log10(1 + f / 700)
    q = 700 * (10 ** (np.linspace(m(0), m(SR / 2), nb + 2) / 2595) - 1)
    f = np.fft.rfftfreq(N, 1 / SR)
    return np.maximum(0, np.minimum((f[None] - q[:-2, None]) / (q[1:-1] - q[:-2])[:, None], (q[2:, None] - f[None]) / (q[2:] - q[1:-1])[:, None]))


def anh(A, cao=128, rong=560, tran=None):
    """Phổ (thời gian x tần số) thành PNG xám trong suốt, trục đứng từ thấp (dưới) lên cao."""
    d = 20 * np.log10(np.abs(A) + 1e-6)
    d = ((d - d.max()) / 65 + 1).clip(0, 1)
    im = np.zeros((d.shape[1], d.shape[0], 4), np.uint8)
    im[..., :3] = (0, 105, 107)
    im[..., 3] = (d.T[::-1] * 255).astype(np.uint8)
    b = io.BytesIO()
    Image.fromarray(im).resize((rong, cao)).quantize(48).save(b, "PNG", optimize=True)
    return base64.b64encode(b.getvalue()).decode()


if __name__ == "__main__":
    R = {}
    # 1. sáu thanh: đường cao độ đo bằng tự tương quan
    R["thanh"] = []
    for ten, chu in (("ngang", "ma"), ("huyen", "mà"), ("sac", "má"), ("hoi", "mả"), ("nga", "mã"), ("nang", "mạ")):
        x = doc(chu, "ma-" + ten)
        F, tt = [], []
        for i in range(0, len(x) - 800, 160):
            k = x[i:i + 800] - x[i:i + 800].mean()
            if np.sqrt((k ** 2).mean()) < .015: continue
            r = np.correlate(k, k, "full")[799:]
            a, b = SR // 400, SR // 100
            j = a + r[a:b].argmax()
            if r[j] > .5 * r[0]: F.append(round(SR / j)); tt.append(round(i / SR, 2))
        R["thanh"].append({"chu": chu, "t": tt, "hz": F})
        print(chu, F)
    # 2. một câu
    cau = "Xin chào, hôm nay trời đẹp quá."
    x = doc(cau, "cau")
    S = stft(x)
    M = mel()
    R["cau"] = {"chu": cau, "giay": round(len(x) / SR, 2), "so_mau": len(x), "khung": S.shape[0], "o_tan_so": S.shape[1], "mel": 80}
    R["anh_pho"] = anh(S[:, :129])
    R["anh_mel"] = anh(np.sqrt(np.abs(S) ** 2 @ M.T) + 1e-9)
    dg = x[::max(1, len(x) // 560)]
    R["song"] = [round(float(np.abs(k).max()), 3) for k in np.array_split(x, 280)]
    # 3. cửa sổ ngắn, dài trên hai nốt 440 và 466 Hz + một tiếng gõ
    t = np.arange(SR) / SR
    z = .4 * np.sin(2 * np.pi * 440 * t) + .4 * np.sin(2 * np.pi * 466 * t)
    z[8000:8016] += 1
    R["cua_so"] = []
    for n in (256, 1024, 4096):
        A = np.abs(stft(z, n, n // 4)).mean(0)
        f = np.fft.rfftfreq(n, 1 / SR)
        v = (f > 380) & (f < 530)
        q = A[v]
        dinh = [round(float(f[v][i]), 1) for i in range(1, len(q) - 1) if q[i] > q[i - 1] and q[i] > q[i + 1] and q[i] > .3 * q.max()]
        R["cua_so"].append({"mau": n, "ms": n / 16, "hz_moi_o": round(SR / n, 1), "dinh": dinh})
        print(R["cua_so"][-1])
    # 4. bỏ pha rồi dựng lại
    A = np.abs(S)
    g = np.random.default_rng(0)
    sai = lambda y: float(np.linalg.norm(np.abs(stft(y))[:len(A)] - A) / np.linalg.norm(A))
    R["du_pha"] = float(np.abs(istft(S, len(x)) - x).max())
    p = np.exp(2j * np.pi * g.random(A.shape))
    R["griffin"] = []
    for i in range(201):
        y = istft(A * p, len(x))
        if i in (0, 1, 5, 20, 50, 100, 200):
            R["griffin"].append({"vong": i, "sai": round(sai(y) * 100, 1)})
            w = wave.open(f"{TMP}/dung-lai-{i}.wav", "w"); w.setparams((1, 2, SR, 0, "NONE", "")); w.writeframes((y.clip(-1, 1) * 32767).astype("<i2").tobytes()); w.close()
        Z = stft(y)[:len(A)]
        p = np.exp(1j * np.angle(Z))
    y0 = istft(A, len(x))
    R["pha_khong"] = round(sai(y0) * 100, 1)
    print({k: v for k, v in R.items() if k in ("cau", "griffin", "du_pha", "pha_khong")}, len(R["anh_pho"]), len(R["anh_mel"]))
    json.dump(R, open("lab/giong-noi.json", "w"), ensure_ascii=False, indent=1)
    # tệp thử cho Whisper
    def ghi(v, ten):
        w = wave.open(f"{TMP}/{ten}.wav", "w"); w.setparams((1, 2, SR, 0, "NONE", "")); w.writeframes((np.clip(v, -1, 1) * 32767).astype("<i2").tobytes()); w.close()
    ghi(np.zeros(SR * 20), "im")
    for i in range(10):
        q = np.random.default_rng(100 + i)
        ghi(.003 * q.normal(size=SR * 20), f"xi-{i}")
        r = np.cumsum(q.normal(size=SR * 20)); r -= np.convolve(r, np.ones(400) / 400, "same")
        ghi(.02 * r / r.std(), f"u-{i}")
    ghi(np.concatenate([x, np.zeros(SR * 20)]), "cau-im")
