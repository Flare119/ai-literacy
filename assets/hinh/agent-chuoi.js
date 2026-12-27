(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="agent-chuoi"]').forEach(f => {
const [a, b] = $$('.keo input', f), [oa, ob] = $$('.keo output', f), vn = (x, n = 1) => x.toLocaleString('vi-VN', { maximumFractionDigits: n });
const ve = () => { const p = +a.value / 100, n = +b.value, c = +($('.chon input:checked', f) || { value: 0 }).value, q = p + (1 - p) * c * p, x = q ** n; oa.textContent = vn(p * 100) + '%'; ob.textContent = n;
$('.agent-chuoi-o', f).innerHTML = Array.from({ length: n }, (_, i) => '<i style="opacity:' + Math.max(.06, q ** (i + 1)) + '"></i>').join('');
$('.so', f).innerHTML = 'Xong cả việc: <b>' + vn(x * 100) + '%</b>' + (c ? '. Mỗi bước sau khi kiểm đúng ' + vn(q * 100, 2) + '%.' : ''); };
f.addEventListener('input', ve); ve();
}); })();
