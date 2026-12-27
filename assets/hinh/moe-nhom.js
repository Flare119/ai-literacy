(() => { const { $, $$, esc, so, cot } = window.AIL; document.querySelectorAll('[data-rieng="moe-nhom"]').forEach(f => {
const D = JSON.parse($('script', f).textContent), b = [...$$('.moe-t button', f)], o = [...$$('.moe-l i', f)]; let c = 0;
const ve = () => { const l = ($('input:checked', f) || $('input[type=radio]', f)).value, nay = new Set(D[c].n[l]), cu = new Set(D.slice(0, c).flatMap(x => x.n[l])), tr = c ? new Set(D[c - 1].n[l]) : null;
 b.forEach((e, i) => e.setAttribute('aria-pressed', i === c)); o.forEach((e, i) => e.className = nay.has(i) ? 'nay' : cu.has(i) ? 'cu' : '');
 const chung = tr ? [...nay].filter(x => tr.has(x)).length : 0, tong = new Set([...cu, ...nay]).size;
 $('.so', f).innerHTML = 'Token “' + esc(D[c].t) + '” gọi 8 nhóm' + (tr ? ', <b>' + chung + '</b> nhóm trùng với token ngay trước.' : '.') + ' Tới đây lớp này đã dùng <b>' + tong + '</b> trong 128 nhóm.'; };
b.forEach((e, i) => e.addEventListener('click', () => { c = i; ve(); })); f.addEventListener('change', ve); ve();
}); })();
