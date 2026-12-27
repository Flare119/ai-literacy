(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="tu-viet-attention-bang"]').forEach(f => {
const T = ['tôi', 'ăn', 'phở'], k = $$('.keo input', f), c = $$('.chon input', f), ra = $('.tu-viet-attention-l', f);
const ve = () => { const X = [[1, 0], [0, 1], k.map(i => +i.value)]; k.forEach(i => { $('output', i.parentNode).textContent = so(i.value).replace('-', '−'); });
 ra.innerHTML = '<b></b>' + T.map(t => '<b>' + t + '</b>').join('') + X.map((q, i) => { const s = X.map((v, j) => c[1].checked && j > i ? -Infinity : (q[0] * v[0] + q[1] * v[1]) / (c[0].checked ? Math.SQRT2 : 1)), m = Math.max(...s), e = s.map(x => Math.exp(x - m)), t = e.reduce((a, b) => a + b);
 return '<b>' + T[i] + '</b>' + e.map(x => { const p = x / t * 100; return '<span style="background:color-mix(in srgb,var(--p) ' + Math.round(p) + '%,var(--nenh));' + (p > 62 ? 'color:var(--tp,#fff)' : 'box-shadow:inset 0 0 0 1px var(--vach)') + '">' + so(p, 0) + '%</span>'; }).join(''); }).join(''); };
[...k, ...c].forEach(i => i.addEventListener('input', ve)); ve();
}); })();
