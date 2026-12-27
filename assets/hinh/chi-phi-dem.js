(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="chi-phi-dem"]').forEach(f => {

const G = [[.1, .125, .01, .5], [2, 2.5, .1, 10], [4, 5, .2, 20]], ten = 'nkpad';
const tien = (g, x, dem) => { const V = x.k * (x.p + 200) + (200 + x.a) * x.k * (x.k - 1) / 2, M = x.p + 200 + (x.k - 1) * (200 + x.a); return ((dem ? M * g[1] + (V - M) * g[2] : V * g[0]) + x.k * x.a * g[3]) / 1e6 * x.n * 26100; };
const chu = t => t >= 1e6 ? so(t / 1e6, 2) + ' tr' : so(Math.round(t / 1000), 0) + ' ng';
const ve = () => { const x = {}; for (const c of ten) { x[c] = +$('[data-k=' + c + ']', f).value; $('[data-o=' + c + ']', f).textContent = so(x[c], 0) + (c === 'd' ? '%' : ''); }
  const g = G[($('input[name=cpd-m]:checked', f) || { value: 1 }).value], d = x.d / 100, a = tien(g, x, 0), b = tien(g, x, 1), c = (1 - d) * a + d * tien(G[0], x, 0), e = (1 - d) * b + d * tien(G[0], x, 1), m = Math.max(a, b, c, e);
  $('.so', f).innerHTML = 'Đang trả <b>' + so(Math.round(a / 1000) * 1000, 0) + ' đồng</b>, có thể còn ' + so(Math.round(Math.min(a, b, c, e) / 1000) * 1000, 0) + ' đồng';
  $('.cot', f).innerHTML = [['Không làm gì', a], ['Bật bộ nhớ đệm', b], ['Chuyển việc dễ', c], ['Cả hai', e]].map(([t, v]) => '<div><b>' + t + '</b><i style="width:' + v / m * 100 + '%"></i><span>' + chu(v) + '</span></div>').join(''); };
f.addEventListener('input', ve); f.addEventListener('change', ve); ve();
}); })();
