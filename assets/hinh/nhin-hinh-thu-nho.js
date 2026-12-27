(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="nhin-hinh-thu-nho"]').forEach(f => {
const { CO, T } = JSON.parse($('script', f).textContent), k = $('input[type=range]', f), cv = $('canvas', f), g = cv.getContext('2d'), Z = 12, W = 112, H = 28;
const nho = document.createElement('canvas'); nho.width = W; nho.height = H; const to = document.createElement('canvas'); to.width = W * Z; to.height = H * Z;
const ve = () => { const i = 9 - k.value, c = CO[i], kieu = ($('input:checked', f) || $('input[type=radio]', f)).value, t = to.getContext('2d', { willReadFrequently: true });
 t.fillStyle = '#fff'; t.fillRect(0, 0, to.width, to.height); t.fillStyle = '#000'; t.textAlign = 'center'; t.textBaseline = 'alphabetic'; t.font = '700 ' + (c * Z / .716) + 'px Arial, Helvetica, sans-serif'; t.fillText('826.200', to.width / 2 + 5, (H / 2 + c / 2) * Z);
 const d = t.getImageData(0, 0, to.width, to.height).data; let a = new Float32Array(W * H);
 for (let y = 0; y < H * Z; y++) for (let x = 0; x < W * Z; x++) a[(y / Z | 0) * W + (x / Z | 0)] += d[(y * W * Z + x) * 4] / Z / Z;
 if (kieu === 'nhoe') { const b = a.slice(), l = (x, y) => b[Math.max(0, Math.min(H - 1, y)) * W + Math.max(0, Math.min(W - 1, x))]; let s = 7; const r = () => (s = s * 16807 % 2147483647) / 2147483647;
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { let v = 0; for (let p = -1; p < 2; p++) for (let q = -1; q < 2; q++) v += l(x + p, y + q) * (2 - Math.abs(p)) * (2 - Math.abs(q)) / 16; a[y * W + x] = v + 51 * Math.sqrt(-2 * Math.log(r())) * Math.cos(6.2832 * r()); } }
 const n = nho.getContext('2d'), m = n.createImageData(W, H); a.forEach((v, j) => { m.data[j * 4] = m.data[j * 4 + 1] = m.data[j * 4 + 2] = v; m.data[j * 4 + 3] = 255; }); n.putImageData(m, 0, 0);
 g.imageSmoothingEnabled = false; g.drawImage(nho, 0, 0, 616, 154); g.strokeStyle = getComputedStyle(f).getPropertyValue('--p') || '#888'; g.lineWidth = 2; for (let x = 0; x < 4; x++) g.strokeRect(x * 154 + 1, 1, 152, 152);
 $('output', f).textContent = c; const p = T[kieu][i] * 100; $('.so', f).innerHTML = 'Đọc đúng cả sáu chữ số: <b>' + (p > 0 && p < 1 ? 'dưới 1' : so(Math.round(p))) + '%</b> số lần thử'; };
f.addEventListener('input', ve); f.addEventListener('change', ve); ve();
}); })();
