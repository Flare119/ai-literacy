(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="chon-chu-tiep-theo-nhiet"]').forEach(f => {

const D = JSON.parse($('script', f).textContent), v = n => $('input[name=' + n + ']:checked', f).value, k = $('input[type=range]', f); let p = [], r = 0, d;
const ve = () => { d = D[v('cct-c')]; const T = +k.value / 10, P = +v('cct-p'), n = d.n[T.toFixed(1)], l = d.t.map(t => t[1] / T), m = Math.max(n, ...l); $('output', f).textContent = so(T);
  p = l.map(x => Math.exp(x - m)); r = Math.exp(n - m); const s = p.reduce((a, b) => a + b, 0) + r; p = p.map(x => x / s); r /= s; let giu = -1;
  if (P < 1) { let c = 0, i = 0; while (i < p.length && c < P) c += p[i++]; if (c >= P) { p = p.map((x, j) => j < i ? x / c : 0); r = 0; giu = i; } }
  $('.cot', f).innerHTML = d.t.slice(0, 7).map((t, i) => [t[0].trim() || '(dấu cách)', p[i] * 100]).concat([['còn lại', (r + p.slice(7).reduce((a, b) => a + b, 0)) * 100]]).map(([t, x]) => '<div><b>' + esc(t) + '</b><i style="width:' + x + '%"></i><span>' + so(x) + '%</span></div>').join('');
  $('.so', f).innerHTML = P < 1 ? (giu > 0 ? 'Top-p giữ lại <b>' + giu + '</b> token, bỏ hết phần đuôi' : 'Bảng quá bẹt: phải giữ hơn 40 token mới đủ') : 'Chọn “' + esc(d.t[0][0].trim()) + '” với xác suất <b>' + so(p[0] * 100) + '%</b>'; $('.chon-chu-tiep-theo-r', f).innerHTML = ''; };
$('button', f).addEventListener('click', () => { const x = []; for (let i = 0; i < 20; i++) { let u = Math.random(), j = 0; while (j < p.length && (u -= p[j]) > 0) j++; x.push(j < p.length ? d.t[j][0].trim() || '(dấu cách)' : 'chữ khác'); } $('.chon-chu-tiep-theo-r', f).innerHTML = x.map(t => '<span>' + esc(t) + '</span>').join(''); });
f.addEventListener('input', ve); ve();
}); })();
