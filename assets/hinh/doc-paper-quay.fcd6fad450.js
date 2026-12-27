(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="doc-paper-quay"]').forEach(f => {
const k = $('input', f), w = 10000 ** (-2 / 16), P = (a, r) => [r * Math.sin(a), -r * Math.cos(a)], dat = (e, o) => { for (const x in o) e.setAttribute(x, o[x]); };
const ve = () => { const p = +k.value, a = p * w, b = (p + 5) * w, [x, y] = P(a, 90), [u, v] = P(b, 90); $('output', f).textContent = p;
 dat($('line.a', f), { x2: x, y2: y }); dat($('line.b', f), { x2: u, y2: v }); dat($('.a2', f), { cx: x, cy: y }); dat($('.b2', f), { cx: u, cy: v });
 dat($('path.c', f), { d: 'M0 0L' + x + ' ' + y + 'A90 90 0 0 1 ' + u + ' ' + v + 'Z' }); $('.so', f).innerHTML = 'Góc giữa hai chấm: <b>' + so(5 * w * 180 / Math.PI, 0) + '°</b>, ở vị trí nào cũng vậy'; }; k.addEventListener('input', ve); ve();
}); })();
