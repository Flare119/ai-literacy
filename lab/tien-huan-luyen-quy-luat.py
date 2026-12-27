# Quy luật mở rộng thu nhỏ: model đếm chữ cái (n-gram trộn bậc 0..5), tăng dữ liệu gấp đôi, đo mất mát trên phần để dành.
import glob, json, math, pathlib, random, collections
G = pathlib.Path(__file__).resolve().parents[3]
f = sorted(glob.glob(str(G / 'research/AI-TECH/**/*.md'), recursive=True)); random.Random(0).shuffle(f)
t = [open(p, errors='ignore').read() for p in f]; thi = ''.join(t[:12])[:60000]; hoc = '\n'.join(t[12:])
V = len(set(hoc + thi)); BAC = 5; O = []
def mat(n):
    D = [collections.defaultdict(collections.Counter) for _ in range(BAC + 1)]; s = hoc[:n]
    for k in range(BAC + 1):
        for i in range(k, n): D[k][s[i-k:i]][s[i]] += 1
    T = [{c: (sum(v.values()), len(v)) for c, v in d.items()} for d in D]; L = 0
    for i in range(BAC, len(thi)):
        p = 1 / V
        for k in range(BAC + 1):                       # Witten-Bell: bậc cao dựa vào bậc thấp khi ít mẫu
            c = thi[i-k:i]; a = T[k].get(c)
            if a: p = (D[k][c][thi[i]] + a[1] * p) / (a[0] + a[1])
        L -= math.log(p)
    return L / (len(thi) - BAC)
n = 10000
while n <= min(len(hoc), 1300000): O.append([n, round(mat(n), 4)]); print(O[-1], flush=True); n *= 2
x = [math.log(a) for a, _ in O]; y = [math.log(b) for _, b in O]; mx, my = sum(x)/len(x), sum(y)/len(y)
so_mu = -sum((a-mx)*(b-my) for a, b in zip(x, y)) / sum((a-mx)**2 for a in x)
json.dump(dict(bang=O, so_mu=so_mu, tong_chu=len(hoc), bang_chu=V), open(pathlib.Path(__file__).with_suffix('.json'), 'w')); print('số mũ', so_mu, len(hoc), V)
