(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="tu-viet-model-nho-co"]').forEach(f => {
const D = JSON.parse($('script', f).textContent), P = (d, k) => d.filter(g => g[0] >= 200).map((g, i) => (i ? 'L' : 'M') + (6 + (g[0] - 200) / 1800 * 588).toFixed(1) + ' ' + (214 - (g[k] - .6) / 1.8 * 204).toFixed(1)).join('');
const ve = () => { const c = $$('.chon input', f); const x = D[+c.find(i => i.checked).value], g = x.d.at(-1), m = x.d.reduce((a, b) => b[2] < a[2] ? b : a);
 $('.h', f).setAttribute('d', P(x.d, 1)); $('.t', f).setAttribute('d', P(x.d, 2)); $('.so', f).innerHTML = so(x.n) + ' tham số. Cuối cùng: học <b>' + so(g[1], 2) + '</b>, canh <b>' + so(g[2], 2) + '</b>. Phần canh thấp nhất ' + so(m[2], 2) + ' ở bước ' + so(m[0]) + '.'; };
$$('input', f).forEach(i => i.addEventListener('change', ve)); ve();
}); })();
