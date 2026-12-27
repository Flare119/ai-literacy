(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="quy-trinh-do"]').forEach(f => {
const T = JSON.parse($('script', f).textContent), vn = x => x.toLocaleString('vi-VN'); const ve = () => { const [m, b] = $$('input:checked', f).map(i => i.value), n = b === 'd' ? 24 : 21, r = T[m], max = Math.max(...r.map(x => x.t));
$('.quy-trinh-do', f).innerHTML = r.map(x => '<div><p><b>' + x.k + '</b><span>' + vn(x.t) + ' token, đúng ' + x[b].join(', ') + '/' + n + '</span></p><i style="width:' + x.t / max * 100 + '%"></i><svg aria-hidden="true"><line x1="0" x2="100%" y1="8" y2="8"/>' + x[b].map(v => '<circle cx="' + v / n * 100 + '%" cy="8" r="6"/>').join('') + '</svg></div>').join(''); };
f.addEventListener('change', ve); ve();
}); })();
