(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="toan-vua-du-doc"]').forEach(f => {
const k = $('input', f), X = g => 20 + (g - 20) * 9, Y = d => 190 - d / 4050 * 160;
const ve = () => { const g = +k.value, d = g * (180 - 2 * g), m = 180 - 4 * g; $('output', f).textContent = g;
 const c = $('circle', f), t = $('.td', f), dy = -m / 4050 * 160 / 9, l = 55 / Math.hypot(1, dy); c.setAttribute('cx', X(g)); c.setAttribute('cy', Y(d));
 t.setAttribute('x1', X(g) - l); t.setAttribute('x2', X(g) + l); t.setAttribute('y1', Y(d) - l * dy); t.setAttribute('y2', Y(d) + l * dy);
 $('.so', f).innerHTML = 'Bán ' + (180 - 2 * g) + ' tô, thu ' + so(d, 0) + ' nghìn đồng. Độ dốc <b>' + (m > 0 ? '+' : m < 0 ? '−' : '') + Math.abs(m) + '</b>: ' + (m > 0 ? 'tăng giá thì thu thêm.' : m < 0 ? 'tăng giá thì thu bớt.' : 'đang ở đỉnh.'); };
k.addEventListener('input', ve); ve();
}); })();
