# Thầy trò cỡ nhỏ: phân loại điểm trên mặt phẳng thành 4 lớp. Trò học nhãn cứng, học bảng của thầy, học chữ của thầy. 30 seed.
import json, pathlib
import numpy as np

def sm(z):
    z = z - z.max(1, keepdims=True); e = np.exp(z)
    return e / e.sum(1, keepdims=True)

TAM = np.array([[0, 0], [1.6, 0], [0, 1.6], [3.2, 3.0]])  # ba lớp nằm sát nhau, một lớp đứng xa

def du_lieu(r, n):
    y = r.integers(0, 4, n)
    return TAM[y] + r.normal(0, .75, (n, 2)), y

def hoc(r, X, P, rong, buoc=1000, T=1., lr=.01):
    # một lớp ẩn tanh, Adam; entropy chéo với bảng P ở nhiệt độ T, nhân T^2
    W = [r.normal(0, 1, (2, rong)) / 2**.5, np.zeros(rong), r.normal(0, 1, (rong, 4)) / rong**.5, np.zeros(4)]
    m = [0 * w for w in W]; v = [0 * w for w in W]
    for k in range(1, buoc + 1):
        h = np.tanh(X @ W[0] + W[1]); z = h @ W[2] + W[3]
        d = (sm(z / T) - P) * T / len(X); b = (d @ W[2].T) * (1 - h * h)
        for i, g in enumerate((X.T @ b, b.sum(0), h.T @ d, d.sum(0))):
            m[i] = .9 * m[i] + .1 * g; v[i] = .999 * v[i] + .001 * g * g
            W[i] = W[i] - lr * (m[i] / (1 - .9**k)) / (np.sqrt(v[i] / (1 - .999**k)) + 1e-8)
    return lambda X: np.tanh(X @ W[0] + W[1]) @ W[2] + W[3]

def mot(seed, nho):
    r = np.random.default_rng(seed); XT, yT = du_lieu(r, 3000); XK, yK = du_lieu(r, 5000); I = np.eye(4); T = 2.
    thay = hoc(r, XT, I[yT], 64); X, y = XT[:nho], yT[:nho]
    diem = lambda f: float((f(XK).argmax(1) == yK).mean() * 100)
    tro = lambda X, P, T=1.: hoc(np.random.default_rng(1000 + seed), X, P, 8, T=T)
    return dict(thay=diem(thay), cung=diem(tro(X, I[y])), chu_thay=diem(tro(X, I[thay(X).argmax(1)])),
                mem=diem(tro(X, sm(thay(X) / T), T)), mem_du_cau=diem(tro(XT, sm(thay(XT) / T), T)))

R = {}
for nho in (20, 60, 200):
    L = [mot(s, nho) for s in range(30)]
    R[nho] = {k: [round(float(np.percentile([l[k] for l in L], p)), 1) for p in (50, 10, 90)] for k in L[0]}
    R[nho]['mem_hon_cung'] = int(sum(np.greater(l['mem'], l['cung']) for l in L))
    print(nho, R[nho], flush=True)
json.dump(R, open(pathlib.Path(__file__).with_suffix('.json'), 'w'))
