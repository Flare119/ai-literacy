(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="toan-vua-du-bon-mon"]').forEach(f => {
const T = ['chào', 'lỗi', 'phép'], k = $('.keo input', f), s = (x, n) => (x < 0 ? '−' : '') + so(Math.abs(x), n);
const ve = () => { const d = +$('.chon input:checked', f).value, y = +k.value, e = [y, 1, .1].map(Math.exp), t = e[0] + e[1] + e[2], p = e.map(x => x / t); $('output', f).textContent = s(y, 1);
 $('.cot', f).innerHTML = cot(p.map((x, i) => [T[i], x * 100]));
 $('.so', f).innerHTML = 'Mất mát <b>' + so(-Math.log(p[d]), 2) + '</b>, độ dốc theo điểm của “chào” <b>' + s(p[0] - (d === 0), 2) + '</b>'; };
$$('input', f).forEach(i => i.addEventListener('input', ve)); ve();
}); })();
